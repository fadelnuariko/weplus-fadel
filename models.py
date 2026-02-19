from extensions import db


class Province(db.Model):
    __tablename__ = "master_province"
    prov_id = db.Column(db.Integer, primary_key=True)
    prov_name = db.Column(db.String(255))


class City(db.Model):
    __tablename__ = "master_city"
    city_id = db.Column(db.Integer, primary_key=True)
    city_name = db.Column(db.String(255))
    prov_id = db.Column(db.Integer, db.ForeignKey("master_province.prov_id"))


class District(db.Model):
    __tablename__ = "master_district"
    dis_id = db.Column(db.Integer, primary_key=True)
    dis_name = db.Column(db.String(255))
    city_id = db.Column(db.Integer, db.ForeignKey("master_city.city_id"))


class Subdistrict(db.Model):
    __tablename__ = "master_subdistrict"
    subdis_id = db.Column(db.Integer, primary_key=True)
    subdis_name = db.Column(db.String(512))
    dis_id = db.Column(db.Integer, db.ForeignKey("master_district.dis_id"))


class PostalCode(db.Model):
    __tablename__ = "master_postal_code"
    postal_id = db.Column(db.Integer, primary_key=True)
    subdis_id = db.Column(db.Integer, db.ForeignKey("master_subdistrict.subdis_id"))
    dis_id = db.Column(db.Integer, db.ForeignKey("master_district.dis_id"))
    city_id = db.Column(db.Integer, db.ForeignKey("master_city.city_id"))
    prov_id = db.Column(db.Integer, db.ForeignKey("master_province.prov_id"))
    postal_code = db.Column(db.Integer)
