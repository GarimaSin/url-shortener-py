from flask import Flask, request, jsonify, redirect, abort
from .util import encode_base62

def create_app(store, idgen, base_url):
    app = Flask(__name__)
    @app.route('/api/v1/data/shorten', methods=['POST'])
    def shorten():
        data = request.get_json(force=True, silent=True)
        if not data or 'url' not in data:
            return jsonify({'error':'invalid request'}), 400
        url = data['url']
        nid = idgen.next_id()
        code = encode_base62(nid)
        try:
            store.put(code, url)
        except Exception:
            return jsonify({'error':'store error'}), 500
        return jsonify({'short_code': code, 'short_url': base_url + '/' + code})
    @app.route('/<short_code>', methods=['GET'])
    def redirect_short(short_code):
        try:
            long = store.get(short_code)
        except KeyError:
            abort(404)
        return redirect(long, code=302)
    return app
