import uuid
from typing import Annotated, Optional

from pydantic import BaseModel, model_validator, Field


class AnalysisRequest(BaseModel):
    testId: uuid.UUID
    testDefect: str
    testMetrics: Annotated[dict[str, str], Field(default_factory=dict[str, str])]
    additionalInfo: Optional[str] = None

    @model_validator(mode='after')
    def validate_test_defect(self):
        if self.testDefect == "":
            raise ValueError("Опишите проблему. Пустую проблему передавать нельзя")

        return self

class Probability(BaseModel):
    factorImpact: float

    @model_validator(mode='after')
    def validate_factor_impact(self):
        if self.factorImpact < 0 or self.factorImpact > 1:
            raise ValueError("Значение вероятности не может быть меньше 0 и больше 1."
                                   f"Фактическое значение - {self.factorImpact}.")

        return self

class AnalysisResponse(BaseModel):
    testId: uuid.UUID
    defectHypothesis: Annotated[dict[str, list[str]], Field(default_factory=dict)]
    hypothesisFactor: Annotated[dict[str, Probability], Field(default_factory=dict)]
    nextStep: Optional[str] = None

    @model_validator(mode='after')
    def validate_same_dictionaries_set(self):
        hypothesis_list = set(self.defectHypothesis.keys())
        factors_list = set(self.hypothesisFactor.keys())

        if hypothesis_list != factors_list:
            raise ValueError("Ключи в справочнике с вероятностями и справочнике с гипотезами не совпадают."
                                   f"Справочник гипотез: {self.defectHypothesis.keys()}."
                                   f"Справочник вероятностей: {self.hypothesisFactor.keys()}.")
        return self

