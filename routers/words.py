# router is an object of the class "APIRouter" and can have some routes
# each route is a combination of:
#
# (1) a path → like /words/bonjour
# (2) a method → GET, POST, PUT, DELETE
# (3) a function → the Python code that handles it
#
# Together, they form one endpoint.


from fastapi import APIRouter

router =APIRouter(
    prefix="/words",
    tags=["Words"]
)
@router.get("/{word}")
def get_word(word: str):
    return {"word": word}