# app/resources/file.py
from flask_restful import Resource
from flask import send_from_directory

class GetUploadedFile(Resource):
    def get(self, filename):
        return send_from_directory('uploads', filename)
