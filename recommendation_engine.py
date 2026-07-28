import mysql.connector
from config import DB_CONFIG
from nltk.tokenize import word_tokenize
from nltk.stem.snowball import FrenchStemmer
from unidecode import unidecode
from stop_words import get_stop_words
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Initialize database connection
def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

# Text processing for content-based filtering
class TextProcessor:
    def __init__(self):
        self.stop_words = get_stop_words('french')
        self.stemmer = FrenchStemmer()
    
    def process_text(self, text):
        text = unidecode(text.lower())
        tokens = word_tokenize(text)
        processed = [self.stemmer.stem(word) for word in tokens 
                    if word not in self.stop_words and word.isalpha()]
        return processed

# Content-based recommendation
class ContentBasedRecommender:
    def __init__(self):
        self.conn = get_db_connection()
        self.cursor = self.conn.cursor()
        self.processor = TextProcessor()
        self.vectorizer = TfidfVectorizer()
        self._prepare_data()
    
    def _prepare_data(self):
        self.cursor.execute("SELECT id, nom, description FROM produit")
        products = self.cursor.fetchall()
        self.product_map = {id: {'name': name, 'description': description} 
                           for id, name, description in products}
        
        documents = [" ".join(self.processor.process_text(prod['description'])) 
                    for prod in self.product_map.values()]
        
        self.tfidf_matrix = self.vectorizer.fit_transform(documents)
        self.cosine_sim = cosine_similarity(self.tfidf_matrix, self.tfidf_matrix)
    
    def get_recommendations(self, product_id, n=4):
        if product_id not in self.product_map:
            return []
        
        sim_scores = list(enumerate(self.cosine_sim[product_id-1]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
        top_similar = sim_scores[1:n+1]
        
        recommendations = []
        for idx, score in top_similar:
            pid = idx + 1  # Convert back to 1-based index
            if pid in self.product_map:
                recommendations.append({
                    'id': pid,
                    'name': self.product_map[pid]['name'],
                    'score': float(score)
                })
        
        return recommendations

# Collaborative filtering recommendation
class CollaborativeRecommender:
    def __init__(self):
        self.conn = get_db_connection()
        self.cursor = self.conn.cursor()
    
    def build_user_item_matrix(self):
        self.cursor.execute("SELECT id FROM user")
        users = [row[0] for row in self.cursor.fetchall()]
        
        self.cursor.execute("SELECT id FROM produit")
        products = [row[0] for row in self.cursor.fetchall()]
        
        matrix = np.zeros((len(users), len(products)))
        
        self.cursor.execute("SELECT id_user, id_produit, note FROM notes")
        for id_user, id_produit, note in self.cursor.fetchall():
            user_idx = users.index(id_user)
            product_idx = products.index(id_produit)
            matrix[user_idx, product_idx] = note
        
        self.user_map = {idx: user_id for idx, user_id in enumerate(users)}
        self.product_map = {idx: prod_id for idx, prod_id in enumerate(products)}
        return matrix
    
    def get_recommendations(self, user_id, n=4):
        matrix = self.build_user_item_matrix()
        
        try:
            user_idx = list(self.user_map.values()).index(user_id)
        except ValueError:
            return []
        
        user_sim = cosine_similarity(matrix)
        sim_users = np.argsort(user_sim[user_idx])[::-1][1:n+1]
        sim_scores = user_sim[user_idx, sim_users]
        
        weighted_ratings = np.dot(sim_scores, matrix[sim_users])
        sum_sim_scores = np.sum(sim_scores)
        
        if sum_sim_scores > 0:
            predicted_ratings = weighted_ratings / sum_sim_scores
        else:
            predicted_ratings = np.zeros(matrix.shape[1])
        
        user_rated = matrix[user_idx] > 0
        predicted_ratings[user_rated] = -1
        
        top_products = np.argsort(predicted_ratings)[::-1][:n]
        
        recommendations = []
        for p in top_products:
            if predicted_ratings[p] > 0:
                product_id = self.product_map[p]
                self.cursor.execute("SELECT nom FROM produit WHERE id = %s", (product_id,))
                product_name = self.cursor.fetchone()[0]
                recommendations.append({
                    'id': product_id,
                    'name': product_name,
                    'score': float(predicted_ratings[p])
                })
        
        return recommendations
    
