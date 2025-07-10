import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, mean_squared_error
import joblib
import os

class MLEngine:
    def __init__(self, model_dir='models'):
        self.model_dir = model_dir
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
        
        self.models = {
            'dropout_prediction': None,
            'grade_prediction': None,
            'course_recommendation': None
        }
        
        self.scalers = {
            'dropout_prediction': StandardScaler(),
            'grade_prediction': StandardScaler(),
            'course_recommendation': StandardScaler()
        }

    def init_models(self):
        """Initialize ML models"""
        # Load or train models
        for model_name in self.models:
            model_path = os.path.join(self.model_dir, f'{model_name}.joblib')
            if os.path.exists(model_path):
                self.models[model_name] = joblib.load(model_path)

    def preprocess_student_data(self, data):
        """Preprocess student data for ML models"""
        df = pd.DataFrame(data)
        
        # Convert categorical variables
        df = pd.get_dummies(df, columns=['department', 'course_level'])
        
        # Normalize numerical columns
        numerical_cols = ['attendance_rate', 'previous_gpa', 'study_hours']
        df[numerical_cols] = df[numerical_cols].fillna(df[numerical_cols].mean())
        
        return df

    def train_dropout_prediction(self, training_data):
        """Train model to predict student dropout risk"""
        X = self.preprocess_student_data(training_data)
        y = X.pop('dropout_risk')
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
        
        # Scale features
        X_train = self.scalers['dropout_prediction'].fit_transform(X_train)
        X_test = self.scalers['dropout_prediction'].transform(X_test)
        
        # Train model
        model = RandomForestClassifier(n_estimators=100)
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        self.models['dropout_prediction'] = model
        joblib.dump(model, os.path.join(self.model_dir, 'dropout_prediction.joblib'))
        
        return accuracy

    def predict_dropout_risk(self, student_data):
        """Predict dropout risk for students"""
        if self.models['dropout_prediction'] is None:
            self.models['dropout_prediction'] = joblib.load(
                os.path.join(self.model_dir, 'dropout_prediction.joblib')
            )
        
        X = self.preprocess_student_data(student_data)
        X = self.scalers['dropout_prediction'].transform(X)
        
        return self.models['dropout_prediction'].predict_proba(X)

    def train_grade_prediction(self, training_data):
        """Train model to predict student grades"""
        X = self.preprocess_student_data(training_data)
        y = X.pop('final_grade')
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
        
        # Scale features
        X_train = self.scalers['grade_prediction'].fit_transform(X_train)
        X_test = self.scalers['grade_prediction'].transform(X_test)
        
        # Train model
        model = GradientBoostingRegressor(n_estimators=100)
        model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        
        self.models['grade_prediction'] = model
        joblib.dump(model, os.path.join(self.model_dir, 'grade_prediction.joblib'))
        
        return mse

    def predict_grades(self, student_data):
        """Predict grades for students"""
        if self.models['grade_prediction'] is None:
            self.models['grade_prediction'] = joblib.load(
                os.path.join(self.model_dir, 'grade_prediction.joblib')
            )
        
        X = self.preprocess_student_data(student_data)
        X = self.scalers['grade_prediction'].transform(X)
        
        return self.models['grade_prediction'].predict(X)

    def generate_insights(self, data):
        """Generate insights from data"""
        insights = {
            'at_risk_students': [],
            'performance_trends': {},
            'course_success_rates': {},
            'attendance_impact': None
        }
        
        if data.get('students'):
            # Analyze student performance
            dropout_risks = self.predict_dropout_risk(data['students'])
            for student, risk in zip(data['students'], dropout_risks):
                if risk[1] > 0.7:  # High risk threshold
                    insights['at_risk_students'].append({
                        'student_id': student['id'],
                        'risk_score': risk[1],
                        'factors': self._analyze_risk_factors(student)
                    })
        
        if data.get('courses'):
            # Analyze course performance
            df = pd.DataFrame(data['courses'])
            insights['course_success_rates'] = {
                'completion_rate': df['completed'].mean(),
                'average_grade': df['grades'].mean(),
                'dropout_rate': df['dropouts'].mean()
            }
        
        if data.get('attendance'):
            # Analyze attendance impact
            df = pd.DataFrame(data['attendance'])
            attendance_correlation = df['attendance_rate'].corr(df['final_grade'])
            insights['attendance_impact'] = {
                'correlation': attendance_correlation,
                'impact_level': 'high' if attendance_correlation > 0.7 else 'medium' if attendance_correlation > 0.4 else 'low'
            }
        
        return insights

    def _analyze_risk_factors(self, student_data):
        """Analyze factors contributing to student risk"""
        risk_factors = []
        
        if student_data.get('attendance_rate', 1.0) < 0.8:
            risk_factors.append({
                'factor': 'Low Attendance',
                'value': student_data['attendance_rate'],
                'impact': 'high'
            })
        
        if student_data.get('previous_gpa', 4.0) < 2.5:
            risk_factors.append({
                'factor': 'Low GPA',
                'value': student_data['previous_gpa'],
                'impact': 'high'
            })
        
        if student_data.get('study_hours', 40) < 10:
            risk_factors.append({
                'factor': 'Insufficient Study Hours',
                'value': student_data['study_hours'],
                'impact': 'medium'
            })
        
        return risk_factors

# Initialize global ML engine instance
ml_engine = MLEngine() 