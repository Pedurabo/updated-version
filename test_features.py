import unittest
from flask import current_app, url_for
from app import create_app, db
from flask_login import login_required
from analytics.ml_engine import ml_engine
from institutions.multi_tenant import tenant_manager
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

    def test_sso_integration(self):
        """Test SSO integration"""
        # Test Google SSO
        response = self.client.get('/auth/login')
        self.assertEqual(response.status_code, 302)
        self.assertTrue('accounts.google.com' in response.location)
        
        # Test SSO callback
        response = self.client.get('/auth/login/callback?code=test_code')
        self.assertEqual(response.status_code, 302)
        self.assertTrue('/dashboard' in response.location)

    def test_analytics_integration(self):
        """Test analytics integration"""
        # Test student performance analytics
        response = self.client.get('/api/analytics/student-performance?student_id=1')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue('gpa_prediction' in data)
        self.assertTrue('dropout_risk' in data)
        
        # Test course performance analytics
        response = self.client.get('/api/analytics/course-performance?course_id=1')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue('average_grade' in data)
        self.assertTrue('completion_rate' in data)

    def test_multi_tenant_support(self):
        """Test multi-tenant support"""
        # Test institution registration
        institution = {
            'id': 'test_inst',
            'name': 'Test Institution',
            'domain': 'test.waldorf.edu',
            'config': {
                'database_uri': 'sqlite:///:memory:',
                'features': ['sso', 'analytics']
            }
        }
        tenant_manager.register_institution(institution)
        
        # Test institution retrieval
        self.assertEqual(
            tenant_manager.institutions['test_inst']['name'],
            'Test Institution'
        )
        
        # Test domain mapping
        self.assertEqual(
            tenant_manager.domain_mapping['test.waldorf.edu'],
            'test_inst'
        )

    def test_api_documentation(self):
        """Test API documentation"""
        # Test Swagger UI
        response = self.client.get('/api/docs')
        self.assertEqual(response.status_code, 200)
        
        # Test OpenAPI specification
        response = self.client.get('/api/swagger.json')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['openapi'], '3.0.0')
        self.assertTrue('paths' in data)

    def test_student_features(self):
        """Test student features"""
        # Test student dashboard
        response = self.client.get('/student/dashboard')
        self.assertEqual(response.status_code, 302)  # Redirects to login
        
        # Login as student
        with self.client.session_transaction() as session:
            session['user_type'] = 'student'
            session['student_id'] = '1'
        
        response = self.client.get('/student/dashboard')
        self.assertEqual(response.status_code, 200)
        
        # Test course enrollment
        response = self.client.get('/student/courses')
        self.assertEqual(response.status_code, 200)

    def test_faculty_features(self):
        """Test faculty features"""
        # Login as faculty
        with self.client.session_transaction() as session:
            session['user_type'] = 'faculty'
            session['faculty_id'] = '1'
        
        # Test faculty dashboard
        response = self.client.get('/faculty/dashboard')
        self.assertEqual(response.status_code, 200)
        
        # Test course management
        response = self.client.get('/faculty/courses')
        self.assertEqual(response.status_code, 200)

    def test_admin_features(self):
        """Test admin features"""
        # Login as admin
        with self.client.session_transaction() as session:
            session['user_type'] = 'admin'
        
        # Test admin dashboard
        response = self.client.get('/admin/dashboard')
        self.assertEqual(response.status_code, 200)
        
        # Test user management
        response = self.client.get('/admin/users')
        self.assertEqual(response.status_code, 200)

    def test_library_features(self):
        """Test library features"""
        # Login as library staff
        with self.client.session_transaction() as session:
            session['user_type'] = 'library'
        
        # Test library dashboard
        response = self.client.get('/library/dashboard')
        self.assertEqual(response.status_code, 200)
        
        # Test resource management
        response = self.client.get('/library/resources')
        self.assertEqual(response.status_code, 200)

    def test_finance_features(self):
        """Test finance features"""
        # Login as finance staff
        with self.client.session_transaction() as session:
            session['user_type'] = 'finance'
        
        # Test finance dashboard
        response = self.client.get('/finance/dashboard')
        self.assertEqual(response.status_code, 200)
        
        # Test transaction management
        response = self.client.get('/finance/transactions')
        self.assertEqual(response.status_code, 200)

    def test_api_endpoints(self):
        """Test API endpoints"""
        # Test student API
        response = self.client.get('/api/students')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(isinstance(data['students'], list))
        
        # Test course API
        response = self.client.get('/api/courses')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(isinstance(data['courses'], list))
        
        # Test analytics API
        response = self.client.get('/api/analytics/student-performance?student_id=1')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue('gpa_prediction' in data)

if __name__ == '__main__':
    unittest.main() 