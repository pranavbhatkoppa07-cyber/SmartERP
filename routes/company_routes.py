from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from database.db import db
from models.company import Company

company_bp = Blueprint("company", __name__)


# -------------------- Add Company --------------------
@company_bp.route("/company", methods=["POST"])
@jwt_required()
def add_company():

    data = request.get_json()

    company = Company(
        company_name=data["company_name"],
        gst_number=data["gst_number"],
        email=data["email"],
        phone=data["phone"],
        address=data["address"]
    )

    db.session.add(company)
    db.session.commit()

    return jsonify({
        "message": "Company added successfully!"
    }), 201


# -------------------- Get All Companies --------------------
@company_bp.route("/companies", methods=["GET"])
@jwt_required()
def get_companies():

    companies = Company.query.all()

    company_list = []

    for company in companies:
        company_list.append({
            "id": company.id,
            "company_name": company.company_name,
            "gst_number": company.gst_number,
            "email": company.email,
            "phone": company.phone,
            "address": company.address
        })

    return jsonify(company_list), 200


# -------------------- Get Company By ID --------------------
@company_bp.route("/company/<int:id>", methods=["GET"])
@jwt_required()
def get_company(id):

    company = Company.query.get(id)

    if not company:
        return jsonify({
            "message": "Company not found!"
        }), 404

    return jsonify({
        "id": company.id,
        "company_name": company.company_name,
        "gst_number": company.gst_number,
        "email": company.email,
        "phone": company.phone,
        "address": company.address
    }), 200
# -------------------- Update Company --------------------
@company_bp.route("/company/<int:id>", methods=["PUT"])
@jwt_required()
def update_company(id):

    company = Company.query.get(id)

    if not company:
        return jsonify({
            "message": "Company not found!"
        }), 404

    data = request.get_json()

    company.company_name = data["company_name"]
    company.gst_number = data["gst_number"]
    company.email = data["email"]
    company.phone = data["phone"]
    company.address = data["address"]

    db.session.commit()

    return jsonify({
        "message": "Company updated successfully!"
    }), 200
# -------------------- Delete Company --------------------
@company_bp.route("/company/<int:id>", methods=["DELETE"])
@jwt_required()
def delete_company(id):

    company = Company.query.get(id)

    if not company:
        return jsonify({
            "message": "Company not found!"
        }), 404

    db.session.delete(company)
    db.session.commit()

    return jsonify({
        "message": "Company deleted successfully!"
    }), 200