from flask import Blueprint, request, jsonify
from sqlalchemy import or_, cast, String
from extensions import db
from models import PostalCode, Province, City, District, Subdistrict
from middleware import token_required

search_bp = Blueprint("search", __name__)

PAGE_SIZE = 25


@search_bp.route("/search/", methods=["GET"])
@token_required
def search():
    """
    GET /search/?q=tangerang&page=1
    Header: Authorization: Bearer <token>

    Searches across province, city, district, subdistrict, and postal code.
    Returns paginated results with page size of 25.
    """
    q = request.args.get("q", "").strip()
    page = request.args.get("page", 1, type=int)

    if not q:
        return jsonify({"error": "Query parameter 'q' is required"}), 400

    if page < 1:
        page = 1

    search_term = f"%{q}%"

    query = (
        db.session.query(
            PostalCode.postal_id,
            Province.prov_name,
            City.city_name,
            District.dis_name,
            Subdistrict.subdis_name,
            PostalCode.postal_code,
        )
        .join(Province, PostalCode.prov_id == Province.prov_id)
        .join(City, PostalCode.city_id == City.city_id)
        .join(District, PostalCode.dis_id == District.dis_id)
        .join(Subdistrict, PostalCode.subdis_id == Subdistrict.subdis_id)
        .filter(
            or_(
                Province.prov_name.ilike(search_term),
                City.city_name.ilike(search_term),
                District.dis_name.ilike(search_term),
                Subdistrict.subdis_name.ilike(search_term),
                cast(PostalCode.postal_code, String).ilike(search_term),
            )
        )
    )

    total = query.count()
    total_pages = (total + PAGE_SIZE - 1) // PAGE_SIZE

    results = query.offset((page - 1) * PAGE_SIZE).limit(PAGE_SIZE).all()

    data = [
        {
            "id": row.postal_id,
            "province": row.prov_name,
            "city": row.city_name,
            "district": row.dis_name,
            "subdistrict": row.subdis_name,
            "postcode": row.postal_code,
        }
        for row in results
    ]

    return jsonify({
        "query": q,
        "page": page,
        "page_size": PAGE_SIZE,
        "total_results": total,
        "total_pages": total_pages,
        "data": data,
    }), 200
