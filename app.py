from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/', methods=['POST'])
def hocsinh():
    try: 
        data = request.get_json()
        if not data or 'students' not in data:
            return jsonify({
                "status": "error",
                "message": "Dữ liệu không hợp lệ. Vui lòng kiểm tra lại format JSON (cần key 'students')."
            }), 400
        students_list = data['students']
        if not isinstance(students_list, list):
             return jsonify({
                "status": "error",
                "message": "Dữ liệu 'students' phải là một danh sách."
            }), 400
        total_students = len(students_list)
        duplicate_students = []
        students_eligible = []
        seen_ids = set()
        seen_eligible_ids = set()
        for sv in students_list:
            if 'student_id' not in sv or 'age' not in sv:
                 return jsonify({
                    "status": "error",
                    "message": "Thiếu trường thông tin (student_id hoặc age) trong bản ghi."
                }), 400
            if sv['student_id'] in seen_ids:
                duplicate_students.append(sv)
            else:
                seen_ids.add(sv['student_id'])
            if sv['age'] < 23:
                if sv['student_id'] not in seen_eligible_ids:
                    students_eligible.append(sv)
                    seen_eligible_ids.add(sv['student_id'])
        response = {
            "status": "success",
            "message": "Danh sách đã được xử lý thành công.",
            "total_students": total_students,
            "duplicate_students": duplicate_students,
            "students_eligible_for_free_ticket": students_eligible
        }
        return jsonify(response), 200
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": f"Đã có lỗi xảy ra: {str(e)}"
        }), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)