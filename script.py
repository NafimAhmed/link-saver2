#
#
# from bson import ObjectId
# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from flask_pymongo import PyMongo
# from datetime import datetime, timedelta
# import os
# from dotenv import load_dotenv
#
# # Load environment variables
# load_dotenv()
#
# # Initialize Flask app
# app = Flask(__name__)
# CORS(app)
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
#             'created_at': datetime.utcnow(),
#             'hit_count': 0  # Initialize hit count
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
# # @app.route('/api/metadata', methods=['POST'])
# # def save_metadata():
# #     """Save website metadata (title, subtitle, description)"""
# #     data = request.get_json()
# #
# #     # Validate input
# #     if not data or 'url' not in data:
# #         return standard_response(
# #             success=False,
# #             status_code=400,
# #             message="URL is required"
# #         )
# #
# #     try:
# #         url = data['url']
# #         title = data.get('title', '')
# #         subtitle = data.get('subtitle', '')
# #         description = data.get('description', '')
# #         user_name = data.get('user_name', 'anonymous')
# #
# #         # Create or update metadata document
# #         result = mongo.db.metadata.update_one(
# #             {'url': url},
# #             {
# #                 '$set': {
# #                     'title': title,
# #                     'subtitle': subtitle,
# #                     'description': description,
# #                     'user_name': user_name,
# #                     'updated_at': datetime.utcnow()
# #                 },
# #                 '$setOnInsert': {
# #                     'created_at': datetime.utcnow()
# #                 }
# #             },
# #             upsert=True
# #         )
# #
# #         if result.upserted_id:
# #             message = "Metadata created successfully"
# #         else:
# #             message = "Metadata updated successfully"
# #
# #         return standard_response(
# #             status_code=201,
# #             message=message,
# #             data={
# #                 'url': url,
# #                 'title': title,
# #                 'subtitle': subtitle,
# #                 'description': description,
# #                 'user_name': user_name
# #             }
# #         )
# #
# #     except Exception as e:
# #         return standard_response(
# #             success=False,
# #             status_code=500,
# #             message=str(e)
# #         )
#
#
#
# @app.route('/api/links/<link_id>', methods=['PUT'])
# def update_link(link_id):
#     """Update an existing URL"""
#     data = request.get_json()
#
#     # Validate input
#     if not data or 'url' not in data:
#         return standard_response(
#             success=False,
#             status_code=400,
#             message="URL is required for update"
#         )
#
#     try:
#         # Check if the link exists
#         existing_link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
#         if not existing_link:
#             return standard_response(
#                 success=False,
#                 status_code=404,
#                 message="Link not found"
#             )
#
#         # Prepare update data
#         update_data = {
#             'url': data['url'],
#             'updated_at': datetime.utcnow()
#         }
#
#         # Add optional fields if provided
#         if 'user_name' in data:
#             update_data['user_name'] = data['user_name']
#
#         # Update the link in MongoDB
#         result = mongo.db.urls.update_one(
#             {'_id': ObjectId(link_id)},
#             {'$set': update_data}
#         )
#
#         if result.modified_count == 1:
#             # Get the updated document
#             updated_link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
#             updated_link = convert_objectid_to_str(updated_link)
#             updated_link['created_at'] = updated_link['created_at'].isoformat() + 'Z'
#             if 'updated_at' in updated_link:
#                 updated_link['updated_at'] = updated_link['updated_at'].isoformat() + 'Z'
#
#             return standard_response(
#                 message="Link updated successfully",
#                 data=updated_link
#             )
#         else:
#             return standard_response(
#                 success=False,
#                 status_code=500,
#                 message="Failed to update link"
#             )
#
#     except Exception as e:
#         return standard_response(
#             success=False,
#             status_code=500,
#             message=str(e))
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# @app.route('/api/metadata', methods=['POST'])
# def save_metadata():
#     """Save website metadata (title, subtitle, description)"""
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
#         user_name = data.get('user_name')
#
#         # Prepare update document with only non-empty/non-null values
#         update_doc = {
#             'updated_at': datetime.utcnow()
#         }
#
#         # Only add fields that are present and not empty/null
#         if 'title' in data and data['title'] not in [None, ""]:
#             update_doc['title'] = data['title']
#         if 'subtitle' in data and data['subtitle'] not in [None, ""]:
#             update_doc['subtitle'] = data['subtitle']
#         if 'description' in data and data['description'] not in [None, ""]:
#             update_doc['description'] = data['description']
#         if user_name and user_name not in [None, ""]:
#             update_doc['user_name'] = user_name
#
#         # Create or update metadata document
#         result = mongo.db.metadata.update_one(
#             {'url': url},
#             {
#                 '$set': update_doc,
#                 '$setOnInsert': {
#                     'created_at': datetime.utcnow(),
#                     'hit_count': 0  # Initialize hit count if new document
#                 }
#             },
#             upsert=True
#         )
#
#         # Get the current state of the document to return
#         current_doc = mongo.db.metadata.find_one({'url': url})
#         current_doc = convert_objectid_to_str(current_doc)
#         current_doc['created_at'] = current_doc['created_at'].isoformat() + 'Z'
#         if 'updated_at' in current_doc:
#             current_doc['updated_at'] = current_doc['updated_at'].isoformat() + 'Z'
#
#         if result.upserted_id:
#             message = "Metadata created successfully"
#         else:
#             message = "Metadata updated successfully (only non-empty fields were updated)"
#
#         return standard_response(
#             status_code=201,
#             message=message,
#             data=current_doc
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
#
#
#
#
#
#
#
#
#
# @app.route('/api/metadata', methods=['GET'])
# def get_metadata():
#     """Get website metadata by URL"""
#     url = request.args.get('url')
#     if not url:
#         return standard_response(
#             success=False,
#             status_code=400,
#             message="URL parameter is required"
#         )
#
#     try:
#         # Find metadata in database
#         metadata = mongo.db.metadata.find_one({'url': url})
#
#         if not metadata:
#             return standard_response(
#                 success=False,
#                 status_code=404,
#                 message="Metadata not found for this URL"
#             )
#
#         # Convert ObjectId to string and format datetime
#         metadata = convert_objectid_to_str(metadata)
#         metadata['created_at'] = metadata['created_at'].isoformat() + 'Z'
#         if 'updated_at' in metadata:
#             metadata['updated_at'] = metadata['updated_at'].isoformat() + 'Z'
#
#         return standard_response(
#             message="Metadata retrieved successfully",
#             data=metadata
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
# @app.route('/api/track', methods=['POST'])
# def track_link():
#     """Track a link hit with MAC address"""
#     data = request.get_json()
#
#     # Validate input
#     if not data or 'url' not in data or 'mac' not in data:
#         return standard_response(
#             success=False,
#             status_code=400,
#             message="Both URL and MAC address are required"
#         )
#
#     try:
#         url = data['url']
#         mac = data['mac']
#
#         # Find the URL in database
#         url_doc = mongo.db.urls.find_one({'url': url})
#
#         if not url_doc:
#             return standard_response(
#                 success=False,
#                 status_code=404,
#                 message="URL not found"
#             )
#
#         # Update hit count
#         mongo.db.urls.update_one(
#             {'_id': url_doc['_id']},
#             {
#                 '$inc': {'hit_count': 1},
#                 '$push': {
#                     'access_logs': {
#                         'mac': mac,
#                         'timestamp': datetime.utcnow()
#                     }
#                 }
#             }
#         )
#
#         return standard_response(
#             message="Link access tracked successfully",
#             data={
#                 'url': url,
#                 'mac': mac,
#                 'total_hits': url_doc.get('hit_count', 0) + 1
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
#
#
#
#
#
#
# # @app.route('/api/stats', methods=['GET'])
# # def get_link_stats():
# #     """Get link hit statistics"""
# #     try:
# #         # Get all URLs with their hit counts
# #         urls = list(mongo.db.urls.find({}, {'url': 1, 'hit_count': 1, '_id': 0}))
# #
# #         # Convert to a more readable format
# #         stats = [{'url': url['url'], 'hit_count': url.get('hit_count', 0)} for url in urls]
# #
# #         return standard_response(
# #             message="Link statistics retrieved successfully",
# #             data={
# #                 'total_links': len(urls),
# #                 'links': stats
# #             }
# #         )
# #
# #     except Exception as e:
# #         return standard_response(
# #             success=False,
# #             status_code=500,
# #             message=str(e)
# #         )
#
#
# # @app.route('/api/stats', methods=['GET'])
# # def get_link_stats():
# #     """Get link hit statistics with optional date range filtering"""
# #     try:
# #         # Get optional date range parameters
# #         start_date_str = request.args.get('start_date')
# #         end_date_str = request.args.get('end_date')
# #
# #         # Initialize date filters
# #         date_filter = {}
# #         if start_date_str or end_date_str:
# #             try:
# #                 if start_date_str:
# #                     start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
# #                     date_filter['$gte'] = start_date
# #                 if end_date_str:
# #                     end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
# #                     # Include the entire end date by adding 1 day
# #                     end_date = end_date + timedelta(days=1)
# #                     date_filter['$lt'] = end_date
# #             except ValueError:
# #                 return standard_response(
# #                     success=False,
# #                     status_code=400,
# #                     message="Invalid date format. Use YYYY-MM-DD"
# #                 )
# #
# #         # Base query projection
# #         projection = {'url': 1, 'hit_count': 1, '_id': 0}
# #
# #         # If date range is specified, we'll need access_logs for filtering
# #         if date_filter:
# #             projection['access_logs'] = 1
# #
# #         # Get all URLs with their basic info
# #         urls = list(mongo.db.urls.find({}, projection))
# #
# #         # Process each URL
# #         stats = []
# #         for url in urls:
# #             url_stat = {
# #                 'url': url['url'],
# #                 'hits': url.get('hit_count', 0)  # Default to total hits
# #             }
# #
# #             # Calculate filtered hits if date range is specified
# #             if date_filter and 'access_logs' in url:
# #                 filtered_hits = 0
# #                 for log in url.get('access_logs', []):
# #                     if ('$gte' in date_filter and log['timestamp'] < date_filter['$gte']) or \
# #                             ('$lt' in date_filter and log['timestamp'] >= date_filter['$lt']):
# #                         continue
# #                     filtered_hits += 1
# #
# #                 url_stat['hits'] = filtered_hits
# #
# #             stats.append(url_stat)
# #
# #         response_data = {
# #             'total_links': len(urls),
# #             'links': stats
# #         }
# #
# #         # Add date range info if filtering was applied
# #         if date_filter:
# #             response_data['date_filter'] = {
# #                 'start_date': start_date_str,
# #                 'end_date': end_date_str
# #             }
# #         else:
# #             response_data['date_filter'] = None
# #
# #         return standard_response(
# #             message="Link statistics retrieved successfully",
# #             data=response_data
# #         )
# #
# #     except Exception as e:
# #         return standard_response(
# #             success=False,
# #             status_code=500,
# #             message=str(e))
#
#
# @app.route('/api/stats', methods=['GET'])
# def get_link_stats():
#     """Get link hit statistics with optional date range filtering"""
#     try:
#         # Get optional date range parameters
#         start_date_str = request.args.get('start_date')
#         end_date_str = request.args.get('end_date')
#
#         # Initialize date filters
#         date_filter = {}
#         if start_date_str or end_date_str:
#             try:
#                 if start_date_str:
#                     start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
#                     date_filter['$gte'] = start_date
#                 if end_date_str:
#                     end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
#                     # Include the entire end date by adding 1 day
#                     end_date = end_date + timedelta(days=1)
#                     date_filter['$lt'] = end_date
#             except ValueError:
#                 return standard_response(
#                     success=False,
#                     status_code=400,
#                     message="Invalid date format. Use YYYY-MM-DD"
#                 )
#
#         # Base query projection - include all needed fields
#         projection = {
#             'url': 1,
#             'hit_count': 1,
#             'user_name': 1,
#             '_id': 1,  # Include the ObjectId
#             'access_logs': 1  # Only needed if date filtering
#         } if date_filter else {
#             'url': 1,
#             'hit_count': 1,
#             'user_name': 1,
#             '_id': 1
#         }
#
#         # Get all URLs with their basic info
#         urls = list(mongo.db.urls.find({}, projection))
#
#         # Process each URL
#         stats = []
#         for url in urls:
#             url_stat = {
#                 'id': str(url['_id']),  # Convert ObjectId to string
#                 'url': url['url'],
#                 'user_name': url.get('user_name', 'anonymous'),  # Default to 'anonymous' if not set
#                 'hits': url.get('hit_count', 0)  # Default to total hits
#             }
#
#             # Calculate filtered hits if date range is specified
#             if date_filter and 'access_logs' in url:
#                 filtered_hits = 0
#                 for log in url.get('access_logs', []):
#                     if ('$gte' in date_filter and log['timestamp'] < date_filter['$gte']) or \
#                             ('$lt' in date_filter and log['timestamp'] >= date_filter['$lt']):
#                         continue
#                     filtered_hits += 1
#
#                 url_stat['hits'] = filtered_hits
#
#             stats.append(url_stat)
#
#         response_data = {
#             'total_links': len(urls),
#             'links': stats
#         }
#
#         # Add date range info if filtering was applied
#         if date_filter:
#             response_data['date_filter'] = {
#                 'start_date': start_date_str,
#                 'end_date': end_date_str
#             }
#         else:
#             response_data['date_filter'] = None
#
#         return standard_response(
#             message="Link statistics retrieved successfully",
#             data=response_data
#         )
#
#     except Exception as e:
#         return standard_response(
#             success=False,
#             status_code=500,
#             message=str(e))
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
# @app.route('/api/links', methods=['GET'])
# def get_urls():
#     """Get all saved URLs"""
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
#                 'save_metadata': {
#                     'method': 'POST',
#                     'path': '/api/metadata',
#                     'description': 'Save website metadata',
#                     'required_fields': {'url': 'string'},
#                     'optional_fields': {
#                         'title': 'string',
#                         'subtitle': 'string',
#                         'description': 'string',
#                         'user_name': 'string'
#                     }
#                 },
#                 'get_metadata': {
#                     'method': 'GET',
#                     'path': '/api/metadata',
#                     'description': 'Get website metadata',
#                     'required_params': {'url': 'string'}
#                 },
#                 'track_link': {
#                     'method': 'POST',
#                     'path': '/api/track',
#                     'description': 'Track a link hit',
#                     'required_fields': {
#                         'url': 'string',
#                         'mac': 'string (MAC address)'
#                     }
#                 },
#                 'get_stats': {
#                     'method': 'GET',
#                     'path': '/api/stats',
#                     'description': 'Get link hit statistics'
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
#     # app.run(debug=True)
#     app.run(host='0.0.0.0', port=5000, debug=True)
#



















from bson import ObjectId
from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
from flask_pymongo import PyMongo
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv
from gridfs import GridFS
from io import BytesIO

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
CORS(app)

# Configure MongoDB
app.config['MONGO_URI'] = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/link_saver')
mongo = PyMongo(app)

# Initialize GridFS
fs = GridFS(mongo.db)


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
    """Save a URL to the database with optional image"""
    # Check if request contains files
    if 'file' in request.files:
        file = request.files['file']
        if file.filename != '':
            # Save file to GridFS
            file_id = fs.put(file, filename=file.filename, content_type=file.content_type)
        else:
            file_id = None
    else:
        file_id = None

    # Get JSON data (if any)
    data = request.form.to_dict() if request.files else request.get_json()

    # Validate input
    if not data or 'url' not in data:
        if file_id:  # Clean up if we saved a file but URL is missing
            fs.delete(file_id)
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
            'hit_count': 0,  # Initialize hit count
            'image_id': str(file_id) if file_id else None
        }

        # Insert into MongoDB
        result = mongo.db.urls.insert_one(url_doc)

        return standard_response(
            status_code=201,
            message="URL saved successfully",
            data={
                'url_id': str(result.inserted_id),
                'url': url,
                'user_name': user_name,
                'has_image': file_id is not None
            }
        )

    except Exception as e:
        if file_id:  # Clean up if error occurred
            fs.delete(file_id)
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )


@app.route('/api/links/<link_id>/image', methods=['GET'])
def get_link_image(link_id):
    """Get the image associated with a link"""
    try:
        # Find the link
        link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
        if not link:
            return standard_response(
                success=False,
                status_code=404,
                message="Link not found"
            )

        if not link.get('image_id'):
            return standard_response(
                success=False,
                status_code=404,
                message="No image associated with this link"
            )

        # Get image from GridFS
        image_file = fs.get(ObjectId(link['image_id']))

        # Return the image file
        return send_file(
            BytesIO(image_file.read()),
            mimetype=image_file.content_type
        )

    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e))




















# @app.route('/api/links/<link_id>', methods=['PUT'])
# def update_link(link_id):
#     """Update an existing URL"""
#     data = request.get_json()
#
#     # Validate input
#     if not data or 'url' not in data:
#         return standard_response(
#             success=False,
#             status_code=400,
#             message="URL is required for update"
#         )
#
#     try:
#         # Check if the link exists
#         existing_link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
#         if not existing_link:
#             return standard_response(
#                 success=False,
#                 status_code=404,
#                 message="Link not found"
#             )
#
#         # Prepare update data
#         update_data = {
#             'url': data['url'],
#             'updated_at': datetime.utcnow()
#         }
#
#         # Add optional fields if provided
#         if 'user_name' in data:
#             update_data['user_name'] = data['user_name']
#
#         # Update the link in MongoDB
#         result = mongo.db.urls.update_one(
#             {'_id': ObjectId(link_id)},
#             {'$set': update_data}
#         )
#
#         if result.modified_count == 1:
#             # Get the updated document
#             updated_link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
#             updated_link = convert_objectid_to_str(updated_link)
#             updated_link['created_at'] = updated_link['created_at'].isoformat() + 'Z'
#             if 'updated_at' in updated_link:
#                 updated_link['updated_at'] = updated_link['updated_at'].isoformat() + 'Z'
#
#             return standard_response(
#                 message="Link updated successfully",
#                 data=updated_link
#             )
#         else:
#             return standard_response(
#                 success=False,
#                 status_code=500,
#                 message="Failed to update link"
#             )
#
#     except Exception as e:
#         return standard_response(
#             success=False,
#             status_code=500,
#             message=str(e))


@app.route('/api/links/<link_id>', methods=['PUT'])
def update_link(link_id):
    """Update an existing URL and/or its image"""
    try:
        # Check if the link exists
        existing_link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
        if not existing_link:
            return standard_response(
                success=False,
                status_code=404,
                message="Link not found"
            )

        # Initialize variables
        file_id = None
        update_data = {'updated_at': datetime.utcnow()}

        # Handle file upload if present
        if 'file' in request.files:
            file = request.files['file']
            if file.filename != '':
                # Delete old image if exists
                if 'image_id' in existing_link and existing_link['image_id']:
                    try:
                        fs.delete(ObjectId(existing_link['image_id']))
                    except:
                        pass

                # Save new file to GridFS
                file_id = fs.put(file, filename=file.filename, content_type=file.content_type)
                update_data['image_id'] = str(file_id)

        # Get JSON data (either from form or separate JSON)
        data = request.form.to_dict() if request.files else request.get_json()

        # Validate at least one update field is present
        if not data and not file_id:
            return standard_response(
                success=False,
                status_code=400,
                message="No update data provided"
            )

        # Add URL update if provided
        if data and 'url' in data:
            update_data['url'] = data['url']

        # Add user_name update if provided
        if data and 'user_name' in data:
            update_data['user_name'] = data['user_name']

        # Update the link in MongoDB
        result = mongo.db.urls.update_one(
            {'_id': ObjectId(link_id)},
            {'$set': update_data}
        )

        if result.modified_count == 1:
            # Get the updated document
            updated_link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
            updated_link = convert_objectid_to_str(updated_link)
            updated_link['created_at'] = updated_link['created_at'].isoformat() + 'Z'
            updated_link['updated_at'] = updated_link['updated_at'].isoformat() + 'Z'

            # Add image URL if exists
            if 'image_id' in updated_link and updated_link['image_id']:
                base_url = request.url_root.rstrip('/')
                updated_link['image_url'] = f"{base_url}/api/links/{link_id}/image"
            else:
                updated_link['image_url'] = None

            updated_link['has_image'] = 'image_id' in updated_link and updated_link['image_id'] is not None

            return standard_response(
                message="Link updated successfully",
                data=updated_link
            )
        else:
            # Clean up if update failed but we saved a new image
            if file_id:
                fs.delete(file_id)
            return standard_response(
                success=False,
                status_code=500,
                message="Failed to update link"
            )

    except Exception as e:
        # Clean up if error occurred but we saved a new image
        if 'file_id' in locals() and file_id:
            fs.delete(file_id)
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )














@app.route('/api/metadata', methods=['POST'])
def save_metadata():
    """Save website metadata (title, subtitle, description)"""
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
        user_name = data.get('user_name')

        # Prepare update document with only non-empty/non-null values
        update_doc = {
            'updated_at': datetime.utcnow()
        }

        # Only add fields that are present and not empty/null
        if 'title' in data and data['title'] not in [None, ""]:
            update_doc['title'] = data['title']
        if 'subtitle' in data and data['subtitle'] not in [None, ""]:
            update_doc['subtitle'] = data['subtitle']
        if 'description' in data and data['description'] not in [None, ""]:
            update_doc['description'] = data['description']
        if user_name and user_name not in [None, ""]:
            update_doc['user_name'] = user_name

        # Create or update metadata document
        result = mongo.db.metadata.update_one(
            {'url': url},
            {
                '$set': update_doc,
                '$setOnInsert': {
                    'created_at': datetime.utcnow(),
                    'hit_count': 0  # Initialize hit count if new document
                }
            },
            upsert=True
        )

        # Get the current state of the document to return
        current_doc = mongo.db.metadata.find_one({'url': url})
        current_doc = convert_objectid_to_str(current_doc)
        current_doc['created_at'] = current_doc['created_at'].isoformat() + 'Z'
        if 'updated_at' in current_doc:
            current_doc['updated_at'] = current_doc['updated_at'].isoformat() + 'Z'

        if result.upserted_id:
            message = "Metadata created successfully"
        else:
            message = "Metadata updated successfully (only non-empty fields were updated)"

        return standard_response(
            status_code=201,
            message=message,
            data=current_doc
        )

    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e)
        )


@app.route('/api/metadata', methods=['GET'])
def get_metadata():
    """Get website metadata by URL"""
    url = request.args.get('url')
    if not url:
        return standard_response(
            success=False,
            status_code=400,
            message="URL parameter is required"
        )

    try:
        # Find metadata in database
        metadata = mongo.db.metadata.find_one({'url': url})

        if not metadata:
            return standard_response(
                success=False,
                status_code=404,
                message="Metadata not found for this URL"
            )

        # Convert ObjectId to string and format datetime
        metadata = convert_objectid_to_str(metadata)
        metadata['created_at'] = metadata['created_at'].isoformat() + 'Z'
        if 'updated_at' in metadata:
            metadata['updated_at'] = metadata['updated_at'].isoformat() + 'Z'

        return standard_response(
            message="Metadata retrieved successfully",
            data=metadata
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
    """Get link hit statistics with optional date range filtering"""
    try:
        # Get optional date range parameters
        start_date_str = request.args.get('start_date')
        end_date_str = request.args.get('end_date')

        # Initialize date filters
        date_filter = {}
        if start_date_str or end_date_str:
            try:
                if start_date_str:
                    start_date = datetime.strptime(start_date_str, '%Y-%m-%d')
                    date_filter['$gte'] = start_date
                if end_date_str:
                    end_date = datetime.strptime(end_date_str, '%Y-%m-%d')
                    # Include the entire end date by adding 1 day
                    end_date = end_date + timedelta(days=1)
                    date_filter['$lt'] = end_date
            except ValueError:
                return standard_response(
                    success=False,
                    status_code=400,
                    message="Invalid date format. Use YYYY-MM-DD"
                )

        # Base query projection - include all needed fields
        projection = {
            'url': 1,
            'hit_count': 1,
            'user_name': 1,
            '_id': 1,  # Include the ObjectId
            'access_logs': 1  # Only needed if date filtering
        } if date_filter else {
            'url': 1,
            'hit_count': 1,
            'user_name': 1,
            '_id': 1
        }

        # Get all URLs with their basic info
        urls = list(mongo.db.urls.find({}, projection))

        # Process each URL
        stats = []
        for url in urls:
            url_stat = {
                'id': str(url['_id']),  # Convert ObjectId to string
                'url': url['url'],
                'user_name': url.get('user_name', 'anonymous'),  # Default to 'anonymous' if not set
                'hits': url.get('hit_count', 0)  # Default to total hits
            }

            # Calculate filtered hits if date range is specified
            if date_filter and 'access_logs' in url:
                filtered_hits = 0
                for log in url.get('access_logs', []):
                    if ('$gte' in date_filter and log['timestamp'] < date_filter['$gte']) or \
                            ('$lt' in date_filter and log['timestamp'] >= date_filter['$lt']):
                        continue
                    filtered_hits += 1

                url_stat['hits'] = filtered_hits

            stats.append(url_stat)

        response_data = {
            'total_links': len(urls),
            'links': stats
        }

        # Add date range info if filtering was applied
        if date_filter:
            response_data['date_filter'] = {
                'start_date': start_date_str,
                'end_date': end_date_str
            }
        else:
            response_data['date_filter'] = None

        return standard_response(
            message="Link statistics retrieved successfully",
            data=response_data
        )

    except Exception as e:
        return standard_response(
            success=False,
            status_code=500,
            message=str(e))












########################################################################



@app.route('/api/links/<link_id>', methods=['DELETE'])
def delete_link(link_id):
    """Delete a link and its associated image"""
    try:
        # Find the link first to check if it exists and get image_id
        link = mongo.db.urls.find_one({'_id': ObjectId(link_id)})
        if not link:
            return standard_response(
                success=False,
                status_code=404,
                message="Link not found"
            )

        # Delete associated image if exists
        if 'image_id' in link and link['image_id']:
            try:
                fs.delete(ObjectId(link['image_id']))
            except:
                # If image deletion fails, continue with link deletion
                pass

        # Delete the link document
        result = mongo.db.urls.delete_one({'_id': ObjectId(link_id)})

        if result.deleted_count == 1:
            return standard_response(
                message="Link deleted successfully"
            )
        else:
            return standard_response(
                success=False,
                status_code=500,
                message="Failed to delete link"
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

        # Get URLs from MongoDB
        urls = list(mongo.db.urls.find(query)
                    .sort('created_at', -1)
                    .limit(limit))

        # Base URL for image links
        base_url = request.url_root.rstrip('/')  # Gets the server's base URL

        formatted_urls = []
        for url in urls:
            url = convert_objectid_to_str(url)
            url['created_at'] = url['created_at'].isoformat() + 'Z'

            # Add image URL if image exists
            if 'image_id' in url and url['image_id']:
                url['image_url'] = f"{base_url}/api/links/{url['_id']}/image"
            else:
                url['image_url'] = None

            # Still keep has_image for backward compatibility
            url['has_image'] = 'image_id' in url and url['image_id'] is not None

            # Remove the raw image_id if you still want to
            if 'image_id' in url:
                del url['image_id']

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



# @app.route('/api/links', methods=['GET'])
# def get_urls():
#     """Get all saved URLs"""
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
#             url['has_image'] = 'image_id' in url and url['image_id'] is not None
#             if 'image_id' in url:
#                 del url['image_id']  # Don't expose the raw image_id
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

##################################################################################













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
                    'description': 'Save a new URL with optional image',
                    'required_fields': {'url': 'string'},
                    'optional_fields': {
                        'user_name': 'string',
                        'file': 'image file'
                    }
                },
                'get_image': {
                    'method': 'GET',
                    'path': '/api/links/<link_id>/image',
                    'description': 'Get image associated with a link'
                },
                'save_metadata': {
                    'method': 'POST',
                    'path': '/api/metadata',
                    'description': 'Save website metadata',
                    'required_fields': {'url': 'string'},
                    'optional_fields': {
                        'title': 'string',
                        'subtitle': 'string',
                        'description': 'string',
                        'user_name': 'string'
                    }
                },
                'get_metadata': {
                    'method': 'GET',
                    'path': '/api/metadata',
                    'description': 'Get website metadata',
                    'required_params': {'url': 'string'}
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
    app.run(host='0.0.0.0', port=5200, debug=True)






