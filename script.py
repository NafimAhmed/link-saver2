
from flask import Flask, request, jsonify
from flask_pymongo import PyMongo
from pymongo import MongoClient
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

@app.route('/api/links', methods=['POST'])
def save_url():
    """Save a URL to the database"""
    data = request.get_json()

    # Validate input
    if not data or 'url' not in data:
        return jsonify({'error': 'URL is required'}), 400

    try:
        url = data['url']
        user_name = data.get('user_name', 'anonymous')

        # Create document
        url_doc = {
            'url': url,
            'user_name': user_name,
            'created_at': datetime.utcnow()
        }

        # Insert into MongoDB
        result = mongo.db.urls.insert_one(url_doc)

        return jsonify({
            'message': 'URL saved successfully',
            'url_id': str(result.inserted_id),
            'url': url,
            'user_name': user_name
        }), 201

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/links', methods=['GET'])
def get_urls():
    """Get all saved URLs"""
    try:
        limit = int(request.args.get('limit', 10))

        # Get URLs from MongoDB
        urls = list(mongo.db.urls.find().sort('created_at', -1).limit(limit))

        # Convert ObjectId to string
        urls = [convert_objectid_to_str(url) for url in urls]

        return jsonify(urls), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/')
def home():
    """Home endpoint with API information"""
    return jsonify({
        'message': 'Welcome to Link Saver API',
        'endpoints': {
            'save_url': {
                'method': 'POST',
                'path': '/api/links',
                'description': 'Save a new URL',
                'required_fields': {'url': 'string'},
                'optional_fields': {'user_name': 'string'}
            },
            'get_urls': {
                'method': 'GET',
                'path': '/api/links',
                'description': 'Get all saved URLs',
                'optional_params': {'limit': 'number (default: 10)'}
            }
        }
    })

if __name__ == '__main__':
    app.run(debug=True)