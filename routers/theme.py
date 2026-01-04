from fastapi import APIRouter, Depends

from database import get_db
from models import Theme

router =APIRouter(
    prefix='/theme',
    tags=['Theme']
)
@router.get('/')
def get_themes(db=Depends(get_db)):
    return {'themes': db.query(Theme).all()}