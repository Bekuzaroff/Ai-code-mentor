
from flask import make_response

from db.db import Users
from decorators.protect_route import protect_route


@protect_route
def get_user_details(user_id):
    try:
        print("this is" + str(user_id))
        user = Users.query.filter_by(user_id=user_id).one_or_404()

        res_body = {
            'data': user.to_dict(),
            "status": "success",
            "message": "get successfully"
        }

        return make_response(res_body, 200)
    except BaseException as e:
    
            error_response = {"error": str(e)}
            status_code = 400
            e = str(e)
             
            print(e)
    
            return make_response(error_response, status_code)

