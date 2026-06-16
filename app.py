import os
import re
import xml.etree.ElementTree as ET
import requests
from flask import Flask, jsonify, render_template

app = Flask(__name__)

FEED_URL = "https://docs.cloud.google.com/feeds/bigquery-release-notes.xml"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/notes')
def get_notes():
    try:
        response = requests.get(FEED_URL)
        response.raise_for_status()
        root = ET.fromstring(response.content)
        
        # The feed uses the Atom namespace
        namespaces = {'atom': 'http://www.w3.org/2005/Atom'}
        entries = []
        for entry in root.findall('atom:entry', namespaces):
            title_node = entry.find('atom:title', namespaces)
            link_node = entry.find('atom:link', namespaces)
            updated_node = entry.find('atom:updated', namespaces)
            content_node = entry.find('atom:content', namespaces)
            
            title = title_node.text if title_node is not None else "No Title"
            link = link_node.attrib.get('href', '') if link_node is not None else ""
            updated = updated_node.text if updated_node is not None else ""
            content = content_node.text if content_node is not None else ""
            
            # Clean HTML tags to create a plain text snippet for Twitter
            clean_content = re.sub('<[^<]+?>', ' ', content)
            # Remove extra whitespaces
            clean_content = re.sub('\s+', ' ', clean_content).strip()
            
            short_content = clean_content[:150] + "..." if len(clean_content) > 150 else clean_content
            
            entries.append({
                'title': title,
                'link': link,
                'updated': updated,
                'content': content,
                'short_content': short_content
            })
        return jsonify(entries)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Use port 5000 or from environment
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, port=port)
