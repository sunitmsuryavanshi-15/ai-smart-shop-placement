from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

business_data = [
    {
        "location": "Pune - Wakad",
        "population": 95000,
        "footfall": 8500,
        "competition": 3,
        "rent": 45000,
        "sales": 185000
    },
    {
        "location": "Pune - Kothrud",
        "population": 120000,
        "footfall": 7200,
        "competition": 6,
        "rent": 60000,
        "sales": 175000
    },
    {
        "location": "Pune - Hinjewadi",
        "population": 85000,
        "footfall": 9800,
        "competition": 4,
        "rent": 50000,
        "sales": 210000
    },
    {
        "location": "Pune - Hadapsar",
        "population": 110000,
        "footfall": 6800,
        "competition": 5,
        "rent": 40000,
        "sales": 160000
    }
]


def calculate_score(data):

    score = (
        (data["footfall"] / 10000) * 40
        + (data["sales"] / 250000) * 30
        + ((10 - data["competition"]) / 10) * 20
        + (1 - data["rent"] / 100000) * 10
    )

    return round(score, 2)


def get_recommendation(data):

    score = calculate_score(data)

    if score >= 70:
        decision = "OPEN SHOP"
        recommendation = (
            "High business potential. Strong customer footfall, "
            "good sales potential and manageable competition."
        )

    elif score >= 55:
        decision = "CONSIDER"
        recommendation = (
            "Moderate business potential. Further market research "
            "is recommended before investing."
        )

    else:
        decision = "AVOID"
        recommendation = (
            "Low business potential. High competition or low demand "
            "may reduce profitability."
        )

    return score, decision, recommendation


def analyze_locations():

    results = []

    for item in business_data:

        data = item.copy()

        score, decision, recommendation = get_recommendation(data)

        data["score"] = score
        data["decision"] = decision
        data["recommendation"] = recommendation

        results.append(data)

    results.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return results


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/data")
def get_data():

    results = analyze_locations()

    return jsonify({
        "results": results,
        "best": results[0]
    })


@app.route("/api/recommend", methods=["POST"])
def recommend():

    data = request.get_json()

    location = data.get("location", "Unknown")
    footfall = int(data.get("footfall", 0))
    competition = int(data.get("competition", 0))
    rent = int(data.get("rent", 0))
    sales = int(data.get("sales", 0))

    custom_data = {
        "location": location,
        "population": 0,
        "footfall": footfall,
        "competition": competition,
        "rent": rent,
        "sales": sales
    }

    score, decision, recommendation = get_recommendation(
        custom_data
    )

    return jsonify({
        "location": location,
        "score": score,
        "decision": decision,
        "recommendation": recommendation
    })


if __name__ == "__main__":
    app.run(debug=True)