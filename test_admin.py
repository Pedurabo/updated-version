import unittest
from flask import current_app, url_for
from app import create_app, db
from flask_login import login_required
from analytics.ml_engine import MLEngine
from institutions.multi_tenant import TenantManager, Institution
import json

class TestFeatures(unittest.TestCase):
    def setUp(self):
        """Set up test environment"""
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        self.client = self.app.test_client()
        db.create_all()

    def tearDown(self):
        """Clean up test environment"""
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_app_exists(self):
        """Test application exists"""
        self.assertFalse(current_app is None)

    def test_app_is_testing(self):
        """Test application is in testing mode"""
        self.assertTrue(current_app.config['TESTING'])

    def test_sso_login_required(self):
        """Test SSO login required decorator"""
        @login_required
        def protected_route():
            return 'Protected'

        with self.client:
            response = self.client.get('/protected')
            self.assertEqual(response.status_code, 302)
            self.assertTrue('/login' in response.location)

    def test_ml_engine(self):
        """Test machine learning engine"""
        ml_engine = MLEngine()
        
        # Test data
        student_data = [{
            'attendance_rate': 0.85,
            'previous_gpa': 3.2,
            'study_hours': 15,
            'department': 'Computer Science',
            'course_level': 'Advanced'
        }]
        
        # Test dropout prediction
        predictions = ml_engine.predict_dropout_risk(student_data)
        self.assertIsNotNone(predictions)
        self.assertTrue(isinstance(predictions[0][0], float))
        
        # Test grade prediction
        student_data[0]['final_grade'] = 3.5  # Add target variable for training
        mse = ml_engine.train_grade_prediction(student_data)
        self.assertIsNotNone(mse)
        
        # Test insights generation
        insights = ml_engine.generate_insights(student_data)
        self.assertIsNotNone(insights)
        self.assertTrue('at_risk_students' in insights)

    def test_multi_tenant(self):
        """Test multi-tenant functionality"""
        tenant_manager = TenantManager()
        
        # Test institution registration
        institution = Institution(
            id='test_inst',
            name='Test Institution',
            domain='test.waldorf.edu',
            config={
                'database_uri': 'sqlite:///:memory:',
                'features': ['sso', 'analytics']
            }
        )
        tenant_manager.register_institution(institution)
        
        # Test institution retrieval
        registered_inst = tenant_manager.institutions.get('test_inst')
        self.assertIsNotNone(registered_inst)
        self.assertEqual(registered_inst.name, 'Test Institution')
        
        # Test domain mapping
        inst_id = tenant_manager.domain_mapping.get('test.waldorf.edu')
        self.assertEqual(inst_id, 'test_inst')

    def test_api_documentation(self):
        """Test API documentation endpoints"""
        # Test Swagger UI endpoint
        response = self.client.get('/api/docs/')
        self.assertEqual(response.status_code, 200)
        
        # Test Swagger JSON endpoint
        response = self.client.get('/api/swagger.json')
        self.assertEqual(response.status_code, 200)
        
        # Validate Swagger JSON structure
        swagger_data = json.loads(response.data)
        self.assertEqual(swagger_data['openapi'], '3.0.0')
        self.assertTrue('paths' in swagger_data)
        self.assertTrue('components' in swagger_data)

    def test_student_api(self):
        """Test student API endpoints"""
        # Test GET students
        response = self.client.get('/api/students')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(isinstance(data, list))
        
        # Test POST student
        new_student = {
            'name': 'John Doe',
            'email': 'john@waldorf.edu',
            'department': 'Computer Science'
        }
        response = self.client.post(
            '/api/students',
            data=json.dumps(new_student),
            content_type='application/json'
        )
        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertEqual(data['name'], 'John Doe')

    def test_analytics_api(self):
        """Test analytics API endpoints"""
        # Test student performance endpoint
        response = self.client.get('/api/analytics/student-performance?student_id=1')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue('gpa' in data)
        self.assertTrue('attendance' in data)
        self.assertTrue('risk_score' in data)

if __name__ == '__main__':
    unittest.main() 