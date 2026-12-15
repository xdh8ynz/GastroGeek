import json

from fastapi import APIRouter, Request, status
from pydantic import ValidationError
from starlette.responses import HTMLResponse, JSONResponse
from starlette.templating import Jinja2Templates

import ai.recipe_generator
from ai.ai_client import client
from core.logger import logger
from core.utility import preprocessing
from models.recipe import Recipe

templates = Jinja2Templates(directory="templates")
router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def show_root_page(request: Request):
    return templates.TemplateResponse(request, "index.html")


# TODO: сделать асинхронной
# TODO: добавить индикатор загрузки
@router.get("/generate", response_class=JSONResponse)
def generate_recipe(ingredients: str):
    recipe = ai.recipe_generator.generate_recipe(ingredients, client)

    try:
        Recipe.model_validate_json(recipe)
        recipe_json = json.loads(preprocessing(recipe))
    except json.JSONDecodeError as decodeException:
        logger.warn("Некорректный JSON: ", decodeException.msg)
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"error": decodeException.msg},
        )
    except ValidationError as _:
        logger.warn("Ошибка: валидация JSON неуспешна")
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"error: validation error"},
        )

    return JSONResponse(content=recipe_json)
