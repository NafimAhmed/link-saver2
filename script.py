#
#
# from flask import Flask, request, jsonify
# from flask_pymongo import PyMongo
# from datetime import datetime
# import os
# from dotenv import load_dotenv
#
# # Load environment variables
# load_dotenv()
#
# # Initialize Flask app
# app = Flask(__name__)
#
# # Configure MongoDB
# app.config['MONGO_URI'] = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/link_saver')
# mongo = PyMongo(app)
#
#
# # Helper function to convert MongoDB ObjectId to string
# def convert_objectid_to_str(doc):
#     if doc and '_id' in doc:
#         doc['_id'] = str(doc['_id'])
#     return doc
#
#
# def standard_response(success=True, status_code=200, message="", data=None):
#     response = {
#         "success": success,
#         "statusCode": status_code,
#         "message": message,
#     }
#     if data is not None:
#         response["data"] = data
#     return jsonify(response), status_code
#
#
# @app.route('/api/links', methods=['POST'])
# def save_url():
#     """Save a URL to the database"""
#     data = request.get_json()
#
#     # Validate input
#     if not data or 'url' not in data:
#         return standard_response(
#             success=False,
#             status_code=400,
#             message="URL is required"
#         )
#
#     try:
#         url = data['url']
#         user_name = data.get('user_name', 'anonymous')
#
#         # Create document
#         url_doc = {
#             'url': url,
#             'user_name': user_name,
#             'created_at': datetime.utcnow()
#         }
#
#         # Insert into MongoDB
#         result = mongo.db.urls.insert_one(url_doc)
#
#         return standard_response(
#             status_code=201,
#             message="URL saved successfully",
#             data={
#                 'url_id': str(result.inserted_id),
#                 'url': url,
#                 'user_name': user_name
#             }
#         )
#
#     except Exception as e:
#         return standard_response(
#             success=False,
#             status_code=500,
#             message=str(e)
#         )
#
#
# @app.route('/api/links', methods=['GET'])
# def get_urls():
#     """
#     Get all saved URLs
#     ---
#     parameters:
#       - name: limit
#         in: query
#         type: integer
#         required: false
#         default: 10
#         description: Maximum number of URLs to return
#       - name: user_name
#         in: query
#         type: string
#         required: false
#         description: Filter URLs by user name
#     responses:
#       200:
#         description: A list of URLs
#         schema:
#           type: object
#           properties:
#             success:
#               type: boolean
#             statusCode:
#               type: integer
#             message:
#               type: string
#             data:
#               type: array
#               items:
#                 type: object
#                 properties:
#                   _id:
#                     type: string
#                   url:
#                     type: string
#                   user_name:
#                     type: string
#                   created_at:
#                     type: string
#                     format: date-time
#     """
#     try:
#         limit = int(request.args.get('limit', 10))
#         user_name = request.args.get('user_name')
#
#         # Build query
#         query = {}
#         if user_name:
#             query['user_name'] = user_name
#
#         # Get URLs from MongoDB with optional filtering
#         urls = list(mongo.db.urls.find(query)
#                     .sort('created_at', -1)
#                     .limit(limit))
#
#         # Convert ObjectId to string and format datetime
#         formatted_urls = []
#         for url in urls:
#             url = convert_objectid_to_str(url)
#             url['created_at'] = url['created_at'].isoformat() + 'Z'
#             formatted_urls.append(url)
#
#         return standard_response(
#             message="URLs retrieved successfully",
#             data=formatted_urls
#         )
#
#     except ValueError:
#         return standard_response(
#             success=False,
#             status_code=400,
#             message="Invalid limit parameter"
#         )
#     except Exception as e:
#         return standard_response(
#             success=False,
#             status_code=500,
#             message=str(e)
#         )
#
#
# @app.route('/')
# def home():
#     """Home endpoint with API information"""
#     return standard_response(
#         message="Welcome to Link Saver API",
#         data={
#             'endpoints': {
#                 'save_url': {
#                     'method': 'POST',
#                     'path': '/api/links',
#                     'description': 'Save a new URL',
#                     'required_fields': {'url': 'string'},
#                     'optional_fields': {'user_name': 'string'}
#                 },
#                 'get_urls': {
#                     'method': 'GET',
#                     'path': '/api/links',
#                     'description': 'Get all saved URLs',
#                     'optional_params': {
#                         'limit': 'number (default: 10)',
#                         'user_name': 'string (filter by user)'
#                     }
#                 }
#             }
#         }
#     )
#
#
# if __name__ == '__main__':
#     app.run(debug=True)


from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from datetime import datetime
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Configure MongoDB
app.config['MONGO_URI'] = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/link_saver')
mongo = PyMongo(app)


# Helper function to convert MongoDB ObjectId to string
def convert_objectid_to_str(doc):
    if doc and '_id' in doc:
        doc['_id'] = str(doc['_id'])
    return doc


def standard_response(success=True, status_code=200, message="", data=None):
    response = {
        "success": success,
        "statusCode": status_code,
        "message": message,
    }
    if data is not None:
        response["data"] = data
    return jsonify(response), status_code


@app.route('/api/links', methods=['POST'])
def save_url():
    """Save a URL to the database"""
    data = request.get_json()

    # Validate input
    if not data or 'url' not in data:
        return standard_response(
            success=False,
            status_code=400,
            message="URL is required"
        )

    try:
        url = data['url']
        user_name = data.get('user_name', 'anonymous')

        # Create document
        url_doc = {
            'url': url,
            'user_name': user_name,
            'created_at': datetime.utcnow(),
            'hit_count': 0  # Initialize hit count
        }

        # Insert into MongoDB
        result = mongo.db.urls.insert_one(url_doc)

        return standard_response(
            status_code=201,
            message="URL saved successfully",
            data={
                'url_id': str(result.inserted_id),
                'url': url,
                'user_name': user_name
            }
        )

    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )


@app.route('/api/track', methods=['POST'])
def track_link():
    """Track a link hit with MAC address"""
    data = request.get_json()

    # Validate input
    if not data or 'url' not in data or 'mac' not in data:
        return standard_response(
            success=False,
            status_code=400,
            message="Both URL and MAC address are required"
        )

    try:
        url = data['url']
        mac = data['mac']

        # Find the URL in database
        url_doc = mongo.db.urls.find_one({'url': url})

        if not url_doc:
            return standard_response(
                success=False,
                status_code=404,
                message="URL not found"
            )

        # Update hit count
        mongo.db.urls.update_one(
            {'_id': url_doc['_id']},
            {
                '$inc': {'hit_count': 1},
                '$push': {
                    'access_logs': {
                        'mac': mac,
                        'timestamp': datetime.utcnow()
                    }
                }
            }
        )

        return standard_response(
            message="Link access tracked successfully",
            data={
                'url': url,
                'mac': mac,
                'total_hits': url_doc.get('hit_count', 0) + 1
            }
        )

    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )


@app.route('/api/stats', methods=['GET'])
def get_link_stats():
    """Get link hit statistics"""
    try:
        # Get all URLs with their hit counts
        urls = list(mongo.db.urls.find({}, {'url': 1, 'hit_count': 1, '_id': 0}))

        # Convert to a more readable format
        stats = [{'url': url['url'], 'hit_count': url.get('hit_count', 0)} for url in urls]

        return standard_response(
            message="Link statistics retrieved successfully",
            data={
                'total_links': len(urls),
                'links': stats
            }
        )

    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )


@app.route('/api/links', methods=['GET'])
def get_urls():
    """Get all saved URLs"""
    try:
        limit = int(request.args.get('limit', 10))
        user_name = request.args.get('user_name')

        # Build query
        query = {}
        if user_name:
            query['user_name'] = user_name

        # Get URLs from MongoDB with optional filtering
        urls = list(mongo.db.urls.find(query)
                    .sort('created_at', -1)
                    .limit(limit))

        # Convert ObjectId to string and format datetime
        formatted_urls = []
        for url in urls:
            url = convert_objectid_to_str(url)
            url['created_at'] = url['created_at'].isoformat() + 'Z'
            formatted_urls.append(url)

        return standard_response(
            message="URLs retrieved successfully",
            data=formatted_urls
        )

    except ValueError:
        return standard_response(
            success=False,
            status_code=400,
            message="Invalid limit parameter"
        )
    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )


@app.route('/')
def home():
    """Home endpoint with API information"""
    return standard_response(
        message="Welcome to Link Saver API",
        data={
            'endpoints': {
                'save_url': {
                    'method': 'POST',
                    'path': '/api/links',
                    'description': 'Save a new URL',
                    'required_fields': {'url': 'string'},
                    'optional_fields': {'user_name': 'string'}
                },
                'track_link': {
                    'method': 'POST',
                    'path': '/api/track',
                    'description': 'Track a link hit',
                    'required_fields': {
                        'url': 'string',
                        'mac': 'string (MAC address)'
                    }
                },
                'get_stats': {
                    'method': 'GET',
                    'path': '/api/stats',
                    'description': 'Get link hit statistics'
                },
                'get_urls': {
                    'method': 'GET',
                    'path': '/api/links',
                    'description': 'Get all saved URLs',
                    'optional_params': {
                        'limit': 'number (default: 10)',
                        'user_name': 'string (filter by user)'
                    }
                }
            }
        }
    )


if __name__ == '__main__':
    # app.run(debug=True)
    app.run(host='0.0.0.0', port=5000, debug=True)