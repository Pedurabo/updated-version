from flask import Blueprint, jsonify
from flask_swagger_ui import get_swaggerui_blueprint
import yaml
import os

# Create API documentation blueprint
api_docs = Blueprint('api_docs', __name__)

# Swagger UI configuration
SWAGGER_URL = '/api/docs'
API_URL = '/api/swagger.json'

# Create Swagger UI blueprint
swagger_ui = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={
        'app_name': "Waldorf University API"
    }
)

# API specification
swagger_spec = {
    'openapi': '3.0.0',
    'info': {
        'title': 'Waldorf University API',
        'description': 'API for Waldorf University Management System',
        'version': '1.0.0',
        'contact': {
            'email': 'api@waldorf.edu'
        }
    },
    'servers': [
        {
            'url': 'http://localhost:5000',
            'description': 'Development server'
        }
    ],
    'components': {
        'securitySchemes': {
            'bearerAuth': {
                'type': 'http',
                'scheme': 'bearer',
                'bearerFormat': 'JWT'
            }
        },
        'schemas': {
            'Student': {
                'type': 'object',
                'properties': {
                    'id': {'type': 'integer'},
                    'name': {'type': 'string'},
                    'email': {'type': 'string'},
                    'department': {'type': 'string'},
                    'enrollment_date': {'type': 'string', 'format': 'date'}
                }
            },
            'Course': {
                'type': 'object',
                'properties': {
                    'id': {'type': 'integer'},
                    'code': {'type': 'string'},
                    'name': {'type': 'string'},
                    'department': {'type': 'string'},
                    'credits': {'type': 'integer'}
                }
            },
            'Faculty': {
                'type': 'object',
                'properties': {
                    'id': {'type': 'integer'},
                    'name': {'type': 'string'},
                    'email': {'type': 'string'},
                    'department': {'type': 'string'},
                    'position': {'type': 'string'}
                }
            },
            'Error': {
                'type': 'object',
                'properties': {
                    'code': {'type': 'integer'},
                    'message': {'type': 'string'}
                }
            }
        }
    },
    'security': [
        {'bearerAuth': []}
    ],
    'paths': {
        '/api/students': {
            'get': {
                'summary': 'Get all students',
                'tags': ['Students'],
                'parameters': [
                    {
                        'name': 'department',
                        'in': 'query',
                        'schema': {'type': 'string'},
                        'description': 'Filter by department'
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'List of students',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'array',
                                    'items': {'$ref': '#/components/schemas/Student'}
                                }
                            }
                        }
                    }
                }
            },
            'post': {
                'summary': 'Create new student',
                'tags': ['Students'],
                'requestBody': {
                    'required': True,
                    'content': {
                        'application/json': {
                            'schema': {'$ref': '#/components/schemas/Student'}
                        }
                    }
                },
                'responses': {
                    '201': {
                        'description': 'Student created',
                        'content': {
                            'application/json': {
                                'schema': {'$ref': '#/components/schemas/Student'}
                            }
                        }
                    }
                }
            }
        },
        '/api/courses': {
            'get': {
                'summary': 'Get all courses',
                'tags': ['Courses'],
                'parameters': [
                    {
                        'name': 'department',
                        'in': 'query',
                        'schema': {'type': 'string'},
                        'description': 'Filter by department'
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'List of courses',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'array',
                                    'items': {'$ref': '#/components/schemas/Course'}
                                }
                            }
                        }
                    }
                }
            }
        },
        '/api/faculty': {
            'get': {
                'summary': 'Get all faculty members',
                'tags': ['Faculty'],
                'responses': {
                    '200': {
                        'description': 'List of faculty members',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'array',
                                    'items': {'$ref': '#/components/schemas/Faculty'}
                                }
                            }
                        }
                    }
                }
            }
        },
        '/api/analytics/student-performance': {
            'get': {
                'summary': 'Get student performance analytics',
                'tags': ['Analytics'],
                'parameters': [
                    {
                        'name': 'student_id',
                        'in': 'query',
                        'schema': {'type': 'integer'},
                        'description': 'Student ID'
                    }
                ],
                'responses': {
                    '200': {
                        'description': 'Student performance data',
                        'content': {
                            'application/json': {
                                'schema': {
                                    'type': 'object',
                                    'properties': {
                                        'gpa': {'type': 'number'},
                                        'attendance': {'type': 'number'},
                                        'risk_score': {'type': 'number'}
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
}

@api_docs.route('/api/swagger.json')
def get_swagger_json():
    """Serve the Swagger JSON specification"""
    return jsonify(swagger_spec)

def init_swagger(app):
    """Initialize Swagger documentation"""
    # Register blueprints
    app.register_blueprint(swagger_ui)
    app.register_blueprint(api_docs)
    
    # Save Swagger spec to file
    spec_dir = os.path.join(app.root_path, 'static', 'api-docs')
    os.makedirs(spec_dir, exist_ok=True)
    
    spec_path = os.path.join(spec_dir, 'swagger.yaml')
    with open(spec_path, 'w') as f:
        yaml.dump(swagger_spec, f) 