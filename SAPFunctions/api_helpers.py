import os
from dotenv import load_dotenv

import requests
import xml.etree.ElementTree as ET
import logging
from requests.auth import HTTPBasicAuth

import SAPFunctions.constants as SAPConstants

# Load Environment Variables
load_dotenv()
ODATA_URL = os.getenv('SAP_ODATA_URL')
ODATA_USER = os.getenv('SAP_ODATA_USER')
ODATA_PASSWORD = os.getenv('SAP_ODATA_PASSWORD')

class APIHelpers:
    @staticmethod
    def get_product_info(product_id: str, query_term: str):
        """
        Fetches product information based on a product ID and query term.
        
        Parameters:
        product_id (str): The ID of the product.
        query_term (str): The term to query for within the product data.
        
        Returns:
        str: The text of the specified property of the product, or None if the property is not found.
        """
        # Validate input parameters
        if not product_id:
            logging.error('Error: product_id is empty or None')
            return None
        
        if not query_term:
            logging.error('Error: query_term is empty or None')
            return None
        
        # Define the product URL
        product_url = f"{ODATA_URL}('{requests.utils.quote(product_id)}')"
        auth = HTTPBasicAuth(ODATA_USER, ODATA_PASSWORD)
        
        try:
            # Send the HTTP request
            response = requests.get(product_url, auth=auth)
            logging.info(f'URL: {product_url}')
            logging.info(f'Status Code: {response.status_code}')
            response.raise_for_status()
        except requests.RequestException as e:
            logging.error(f'Failed to retrieve product info: {e}')
            return None
        
        try:
            # Parse the XML response
            root = ET.fromstring(response.content)
        except ET.ParseError as e:
            logging.error(f'Failed to parse XML: {e}')
            return None
        
        # Look up the XML tag name based on the query_term
        xml_tag_name = SAPConstants.PROPERTY_MAPPING.get(query_term.lower())
        if xml_tag_name is None:
            logging.error(f'Unknown query term: {query_term}')
            return None
        
        # Extract the specified property from the XML data
        property_element = root.find(f'.//{xml_tag_name}', namespaces={'d': 'http://schemas.microsoft.com/ado/2007/08/dataservices'})
        if property_element is None:
            logging.error(f'{xml_tag_name} tag not found in the XML data')
            return None
        
        return property_element.text


    @staticmethod    
    def get_product_reviews(product_id: str):
        review_url = f"{ODATA_URL}('{requests.utils.quote(product_id)}')/Reviews"
        auth = HTTPBasicAuth(ODATA_USER, ODATA_PASSWORD)
        
        # Pass the auth object to the get request
        response = requests.get(review_url, auth=auth)
        
        if response.status_code != 200:
            logging.error(f'Failed to retrieve reviews: {response.text}')
            return None
        
        try:
            # Parse the XML response
            root = ET.fromstring(response.content)
        except ET.ParseError as e:
            logging.error(f'Failed to parse reviews data as XML: {e}')
            return None
        
        # Extract the reviews from the XML data
        reviews = []
        for entry in root.findall('.//{http://www.w3.org/2005/Atom}entry'):
            review_data = {}
            content = entry.find('.//{http://schemas.microsoft.com/ado/2007/08/dataservices/metadata}properties')
            if content is not None:
                for child in content:
                    tag = child.tag.split('}')[-1]  # Remove namespace from tag
                    review_data[tag] = child.text
            reviews.append(review_data)
        
        return reviews

    @staticmethod
    def search_sap_es5(productDescription: str):
        logging.debug(f'search_sap_es5 called with: {productDescription}')
        auth = HTTPBasicAuth(ODATA_USER, ODATA_PASSWORD)
        
        query = {
            "$filter": f"substringof('{productDescription}', Description)",
            "$format": "json"
        }
        try:
            response = requests.get(ODATA_URL, params=query, auth=auth)
            response.raise_for_status()
            data = response.json()
            products = data.get('d', {}).get('results', [])
            if products:
                return products[0]  # Assuming you're interested in the first matching product
        except requests.RequestException as e:
            logging.error(f'Failed to fetch data from OData service: {str(e)}')
            
        return None

    @staticmethod
    def get_product_recommendation(productDescription: str, user_input: str): 
        logging.debug(f'get_product_recommendation called with: {productDescription}, {user_input}')
        product_info = APIHelpers.search_sap_es5(productDescription)
        if product_info:
            # product found in SAP ES5, return product info
            return {
                "productInfo": product_info
            }
        else:
            recommendation = APIHelpers.fallback_to_openai(productDescription, user_input)
            return {
                "openAIRecommendation": recommendation
            }