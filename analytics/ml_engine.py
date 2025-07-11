import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, mean_squared_error
import joblib
import os
from typing import Optional, Dict, Union

class MLEngine:
    def __init__(self, model_dir='models'):
        self.model_dir = model_dir
        if not os.path.exists(model_dir):
            os.makedirs(model_dir)
        
        self.models: Dict[str, Optional[Union[RandomForestClassifier, GradientBoostingRegressor]]] = {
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
        try:
            insights = {
                'at_risk_students': [],
                'performance_trends': {},
                'course_success_rates': {},
                'attendance_impact': None,
                'library_stats': {
                    'total_books': 0,
                    'active_loans': 0,
                    'overdue_items': 0,
                    'popular_categories': []
                }
            }
            
            # Library-specific insights
            if data.get('library'):
                resources = data.get('resources', [])
                loans = data.get('loans', [])
                users = data.get('users', [])
                
                insights['library_stats'] = {
                    'total_books': len(resources),
                    'active_loans': len(loans),
                    'overdue_items': sum(1 for loan in loans if loan.get('overdue', False)),
                    'popular_categories': self._get_popular_categories(resources)
                }
            
            return insights
        except Exception as e:
            # Return basic insights if there's an error
            return {
                'library_stats': {
                    'total_books': 0,
                    'active_loans': 0,
                    'overdue_items': 0,
                    'popular_categories': []
                }
            }
    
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

    def _get_popular_categories(self, resources):
        """Get most popular resource categories"""
        try:
            categories = {}
            for resource in resources:
                category = resource.get('category', 'Uncategorized')
                categories[category] = categories.get(category, 0) + 1
            
            # Sort by count and return top 5
            sorted_categories = sorted(categories.items(), key=lambda x: x[1], reverse=True)
            return [cat[0] for cat in sorted_categories[:5]]
        except Exception:
            return []

# Initialize global ML engine instance
ml_engine = MLEngine() 