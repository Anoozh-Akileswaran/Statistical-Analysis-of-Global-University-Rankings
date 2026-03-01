from flask import Flask, request, jsonify
from sqlalchemy import create_engine, MetaData, Table
from sqlalchemy.exc import SQLAlchemyError

app = Flask(__name__)

# Database connection configuration
DATABASE_URL = "postgresql://demo2:mysecretpassword@localhost:54321/postgres"

# Initialize SQLAlchemy engine
engine = create_engine(DATABASE_URL)


@app.route('/api/academic-ranking', methods=['GET'])
def get_academic_ranking():
    try:
        # Parse query parameters
        data = request.get_json()
        required_fields = ["name", "Time", "Ranking_Type"]

        for field in required_fields:
            if field not in data or data[field] == "":
                return jsonify({"error": f"Missing or empty field: {field}"}), 400

        name = data.get('name')
        time = data.get('Time')
        ranking_type = data.get('Ranking_Type')

        if not time:
            print(time)
            return jsonify({"error": "Time must be an integer"}), 400

        if ranking_type != "Academic_Ranking":
            return jsonify({"error": "Invalid Ranking_Type"}), 400


        # Query database
        with engine.connect() as connection:
            query = """
                SELECT * FROM Academic_Ranking 
                WHERE name = %s AND Time = %s AND Ranking_Type = %s;
            """
            result = connection.execute(query, (name, time, ranking_type)).fetchall()

        if not result:
            return jsonify({"message": "No records found"}), 404

        return jsonify([dict(row) for row in result]), 200
    except SQLAlchemyError as e:
        return jsonify({"error": str(e)}), 500

#Only create
@app.route('/api/academic-ranking', methods=['POST'])
def post_academic_ranking():
    try:

        print(request)
        data = request.get_json()
        required_fields = ["name", "Time", "Ranking_Type"]

        for field in required_fields:
            if field not in data or data[field] == "":
                return jsonify({"error": f"Missing or empty field: {field}"}), 400
        name = data.get('name')
        time = data.get('Time')
        ranking_type = data.get('Ranking_Type')
        indicator_pcp = data.get('indicator_pcp')
        indicator_award = data.get('indicator_award')
        indicator_hici = data.get('indicator_hici')
        indicator_pub = data.get('indicator_pub')
        indicator_ns = data.get('indicator_ns')
        indicator_alumni = data.get('indicator_alumni')
        region = data.get('region')
        print("Post")
        # Validation
        print(time)
        if not isinstance(time, int):
            return jsonify({"error": "Time must be an integer"}), 400
        if ranking_type != "Academic_Ranking":
            return jsonify({"error": "Invalid Ranking_Type"}), 900
        with engine.connect() as connection:
            query = """
                SELECT * FROM Academic_Ranking 
                WHERE name = %s AND Time = %s AND Ranking_Type = %s;
            """
            result = connection.execute(query, (name, time, ranking_type)).fetchall()
        if result:
            return jsonify({"message": "Already exists, uniqueness constrain violation"}), 404

        # Insert into database
        with engine.connect() as connection:
            query = """
                INSERT INTO Academic_Ranking (name, time, ranking_type, indicator_pcp, indicator_award, indicator_hici, indicator_pub, indicator_ns, indicator_alumni, region)
                VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
            """
            connection.execute(query, (
                name,
                time,
                ranking_type,
               indicator_pcp,
               indicator_award,
                 indicator_hici,
                indicator_pub,
                 indicator_ns,
                indicator_alumni,
                region
            ))

        return jsonify({"message": "Record added successfully"}), 201
    except SQLAlchemyError as e:
        return jsonify({"error": str(e)}), 500

#Create and modify

@app.route('/api/academic-ranking', methods=['PUT'])
def update_academic_ranking():
        data = request.get_json()
        required_fields = ["name", "Time", "Ranking_Type"]

        for field in required_fields:
            if field not in data or data[field] == "":
                return jsonify({"error": f"Missing or empty field: {field}"}), 400
        name = data.get('name')
        time = data.get('Time')
        ranking_type = data.get('Ranking_Type')
        indicator_pcp = data.get('indicator_pcp')
        indicator_award = data.get('indicator_award')
        indicator_hici = data.get('indicator_hici')
        indicator_pub = data.get('indicator_pub')
        indicator_ns = data.get('indicator_ns')
        indicator_alumni = data.get('indicator_alumni')
        region = data.get('region')




        with engine.connect() as connection:
            query = """
                       SELECT * FROM Academic_Ranking 
                       WHERE name = %s AND Time = %s AND Ranking_Type = %s;
                   """
            # Check if tuple exist
            result = connection.execute(query, (name, time, ranking_type)).fetchall()
            if result:
                query2 = """
                                       UPDATE Academic_Ranking 
                                       SET indicator_pcp = %s, indicator_award = %s, indicator_hici = %s,
                                        indicator_pub = %s, indicator_ns = %s,
                                       indicator_alumni = %s, region = %s
                                       WHERE name = %s AND Time = %s AND Ranking_Type = %s;
                                   """
                connection.execute(query2, (
                indicator_pcp, indicator_award, indicator_hici, indicator_pub, indicator_ns,
                indicator_alumni,region, name, time, ranking_type))
                return jsonify({"message": "Academic ranking updated successfully"}), 200
            else:
                query = """
                                INSERT INTO Academic_Ranking (name, time, ranking_type, indicator_pcp, indicator_award, indicator_hici, indicator_pub, indicator_ns, indicator_alumni, region)
                                VALUES(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
                            """
                connection.execute(query, (
                    name,
                    time,
                    ranking_type,
                    indicator_pcp,
                    indicator_award,
                    indicator_hici,
                    indicator_pub,
                    indicator_ns,
                    indicator_alumni,
                    region
                ))



@app.route('/api/academic-ranking', methods=['DELETE'])
def delete_academic_ranking():
        data = request.get_json()
        required_fields = ["name", "Time", "Ranking_Type"]

        for field in required_fields:
            if field not in data or data[field] == "":
                return jsonify({"error": f"Missing or empty field: {field}"}), 400

        query = """
            DELETE FROM Academic_Ranking
            WHERE name = %s AND time = %s AND ranking_type = %s
        """
        with engine.connect() as connection:
            result = connection.execute(query, (data["name"],
               data["Time"],
               data["Ranking_Type"]))

        if result.rowcount == 0:
            return jsonify({"message": "No record found to delete"}), 404

        return jsonify({"message": "deleted successfully"}), 200


# Additional routes for PUT and DELETE can be defined similarly

if __name__ == '__main__':
    app.run(debug=True)
