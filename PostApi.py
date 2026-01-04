from flask import Flask,request,jsonify
from flask_cors import CORS
My_Api = Flask(__name__)
CORS(My_Api)
@My_Api.route("/analiz" , methods= ["POST"])
def A():
    veri = request.get_json()
    metin = veri.get("metin")
    return jsonify(
    { "metin": metin,
    "uzunluk": len(metin),
    "kelimes": len(metin.split())
    }
    )


if __name__ == "__main__":
	My_Api.run(debug = True)