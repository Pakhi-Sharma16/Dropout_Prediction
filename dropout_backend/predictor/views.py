from django.shortcuts import render
import joblib
import numpy as np
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

# Load model
model = joblib.load("predictor/models/dropout_model.joblib")


# 🔥 EXISTING PREDICT FUNCTION
@csrf_exempt
def predict(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            # Encode categorical data
            gender = 1 if data['Gender'] == "Male" else 0
            internet = 1 if data['Internet_Access'] == "Yes" else 0
            job = 1 if data['Part_Time_Job'] == "Yes" else 0
            scholarship = 1 if data['Scholarship'] == "Yes" else 0

            # Year
            year2 = 1 if data['Year'] == "Year 2" else 0
            year3 = 1 if data['Year'] == "Year 3" else 0
            year4 = 1 if data['Year'] == "Year 4" else 0

            # Department
            dept_business = 1 if data['Department'] == "Business" else 0
            dept_cs = 1 if data['Department'] == "CS" else 0
            dept_eng = 1 if data['Department'] == "Engineering" else 0
            dept_sci = 1 if data['Department'] == "Science" else 0

            # Parental Education
            edu_hs = 1 if data['Parental_Education'] == "High School" else 0
            edu_master = 1 if data['Parental_Education'] == "Master" else 0
            edu_phd = 1 if data['Parental_Education'] == "PhD" else 0

            # Feature vector
            features = [
                data['Age'],
                gender,
                data['Family_Income'],
                internet,
                data['Study_Hours_per_Day'],
                data['Attendance_Rate'],
                data['Assignment_Delay_Days'],
                data['Travel_Time_Minutes'],
                job,
                scholarship,
                data['Stress_Index'],
                data['GPA'],
                data['Year_GPA'],
                data['CGPA'],
                data['fee_status'],
                data['activities'],
                year2,
                year3,
                year4,
                dept_business,
                dept_cs,
                dept_eng,
                dept_sci,
                edu_hs,
                edu_master,
                edu_phd
            ]

            input_data = np.array([features])

            prob = model.predict_proba(input_data)[0][1]
            confidence = prob * 100

            # Risk category
            if prob >= 0.7:
                risk = "High"
            elif prob >= 0.4:
                risk = "Medium"
            else:
                risk = "Low"

            # Financial logic
            if data['Scholarship'] == "Yes":
                if data['fee_status'] == 1:
                    financial_status = "Covered by Scholarship"
                    financial_risk = False
                else:
                    financial_status = "Scholarship – verify dues"
                    financial_risk = False
            else:
                if data['fee_status'] == 1:
                    financial_status = "Paid"
                    financial_risk = False
                else:
                    financial_status = "Pending"
                    financial_risk = True

            # Recommendations
            recommendations = []

            if data['Attendance_Rate'] < 75:
                recommendations.append("Improve attendance (aim for 75%+)")

            if data['Study_Hours_per_Day'] < 2:
                recommendations.append("Increase daily study hours")

            if data['GPA'] < 6:
                recommendations.append("Focus on academic improvement")

            if data['Stress_Index'] > 7:
                recommendations.append("Provide stress management support")

            if data['Assignment_Delay_Days'] > 3:
                recommendations.append("Submit assignments on time")

            if data['Scholarship'] == "No" and data['fee_status'] == 0:
                recommendations.append("Fee payment pending – financial intervention needed")

            if data['activities'] == 0:
                recommendations.append("Encourage participation in activities")

            if not recommendations:
                recommendations.append("Student is performing well")

            # Analysis
            analysis = {
                "attendance_status": "Good" if data['Attendance_Rate'] >= 75 else "Low",
                "academic_status": "Good" if data['GPA'] >= 6 else "Weak",
                "engagement_level": "Active" if data['activities'] == 1 else "Low",
                "financial_status": financial_status
            }

            return JsonResponse({
                "risk_score": float(prob),
                "risk_level": risk,
                "confidence": round(confidence, 2),
                "recommendations": recommendations,
                "analysis": analysis,
                "financial_risk": financial_risk
            })

        except Exception as e:
            return JsonResponse({"error": str(e)})


def get_students(request):
    students = [
        {"name": "Arjun Verma", "class": "6A"},
        {"name": "Myra Yadav", "class": "8B"},
        {"name": "Riya Kumar", "class": "10A"}
    ]
    return JsonResponse(students, safe=False)

import pandas as pd

@csrf_exempt
def upload_students(request):

    # ✅ Handle GET request (so no error in browser)
    if request.method == "GET":
        return JsonResponse({"message": "Upload endpoint working. Use POST to upload CSV."})

    # ✅ Handle POST request
    if request.method == "POST":
        try:
            file = request.FILES.get("file")

            if not file:
                return JsonResponse({"error": "No file uploaded"})

            df = pd.read_csv(file)

            results = []

            for _, row in df.iterrows():
                try:
                    gender = 1 if row['Gender'] == "Male" else 0
                    internet = 1 if row['Internet_Access'] == "Yes" else 0
                    job = 1 if row['Part_Time_Job'] == "Yes" else 0
                    scholarship = 1 if row['Scholarship'] == "Yes" else 0

                    year2 = 1 if row['Year'] == "Year 2" else 0
                    year3 = 1 if row['Year'] == "Year 3" else 0
                    year4 = 1 if row['Year'] == "Year 4" else 0

                    dept_business = 1 if row['Department'] == "Business" else 0
                    dept_cs = 1 if row['Department'] == "CS" else 0
                    dept_eng = 1 if row['Department'] == "Engineering" else 0
                    dept_sci = 1 if row['Department'] == "Science" else 0

                    edu_hs = 1 if row['Parental_Education'] == "High School" else 0
                    edu_master = 1 if row['Parental_Education'] == "Master" else 0
                    edu_phd = 1 if row['Parental_Education'] == "PhD" else 0

                    features = [
                        row['Age'],
                        gender,
                        row['Family_Income'],
                        internet,
                        row['Study_Hours_per_Day'],
                        row['Attendance_Rate'],
                        row['Assignment_Delay_Days'],
                        row['Travel_Time_Minutes'],
                        job,
                        scholarship,
                        row['Stress_Index'],
                        row['GPA'],
                        row['Year_GPA'],
                        row['CGPA'],
                        row['fee_status'],
                        row['activities'],
                        year2,
                        year3,
                        year4,
                        dept_business,
                        dept_cs,
                        dept_eng,
                        dept_sci,
                        edu_hs,
                        edu_master,
                        edu_phd
                    ]

                    input_data = np.array([features])
                    prob = model.predict_proba(input_data)[0][1]

                    results.append({
                        "name": row.get("Name", "Student"),
                        "risk": round(prob * 100, 2),
                        "risk_level": "High" if prob > 0.7 else "Medium" if prob > 0.4 else "Low"
                    })

                except Exception:
                    continue

            return JsonResponse(results, safe=False)

        except Exception as e:
            return JsonResponse({"error": str(e)})