from SearchEngine.cache import save_cache
from flask import Flask, request, jsonify
import SearchEngine.query as SQ
import time
import base64
app = Flask(__name__)
index_file = open("/Users/egatchal/Desktop/Projects/index_data/index_SH/index.txt", "r")
query_data= {}
# members API Route

@app.route("/api/urls", methods=['POST'])
def urls():
    data = request.json
    start_time = time.time()
    urls = SQ.start_query(data['query'], index_file)
    end_time = time.time()
    print(f"Query Time:", end_time-start_time)
    query_data = {"urls": urls}

    return jsonify(query_data)

@app.after_request
def after_request(response):
    for k, v in SQ.query_postings.items():
        SQ.query_cache.put(k, v)
    SQ.query_postings.clear()
    save_cache(SQ.query_cache)
    return response
# def urls(query):
#     data = request.json
#     print(data)
#     urls = find_query(data['query'], filepath_index, filepath_index_list)
#     queries = {"urls": urls}
#     return queries

# @app.route("/query")
# def query():
#     data = request.json
#     urls = find_query(data['query'], filepath_index, filepath_index_list)
#     query_data = {"urls": urls}
#     return jsonify(query_data)

# save_cache_thread = threading.Thread(target=save_cache_periodically)
# save_cache_thread.daemon = True  # Daemonize the thread so it exits when the main thread exits
# save_cache_thread.start()

if __name__ == "__main__":
    app.run(debug=True)
    
