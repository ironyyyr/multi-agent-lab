import uuid
from typing import Annotated, Optional

from pydantic import BaseModel, model_validator, ValidationError, Field


class AnalysisRequest(BaseModel):
    testId: uuid.UUID
    testDefect: str
    testMetrics: Annotated[dict[str, str], Field(default_factory=dict[str, str])]
    additionalInfo: Optional[str] = None

class Probability(BaseModel):
    factorImpact: float

    @model_validator(mode='after')
    def validate_factor_impact(self):
        if self.factorImpact < 0 or self.factorImpact > 1:
            return ValidationError("Значение вероятности не может быть больше 1 и меньше 0."
                                   "Фактическое значение - {self.factorImpact}.")

        return self

class AnalysisResponse(BaseModel):
    testId: uuid.UUID
    defectHypothesis: Annotated[dict[str, list[str]], Field(default_factory=dict[str, list[str]])]
    hypothesisFactor: Annotated[dict[str, Probability], Field(default_factory=dict[str, Probability])]
    nextStep: Optional[str] = None

    @model_validator(mode='after')
    def validate_keys_in_dictionary(self):
        hypothesis_list = set(self.defectHypothesis.keys())
        factors_list = set(self.hypothesisFactor.keys())

        if hypothesis_list != factors_list:
            return ValidationError(f"Ключи в справочнике с вероятностями и справочнике с гипотезами не совпадают."
                                   "Справочник гипотез: {self.defectHypothesis.keys()}."
                                   "Справочник вероятностей: {self.hypothesisFactor.keys()}.")
        return self

    @model_validator(mode='after')
    def validate_length_of_keys_dictionaries(self):
        if self.hypothesisFactor.keys() != self.defectHypothesis.keys():
            return ValueError(f"Количество дефектов в справочнике с гипотезами и справочнике с "
                              "вероятностями гипотез не совпадают."
                              "Количество гипотез - {len(self.defectHypothesis.keys())}."
                              "Количество ключей в справочнике с вероятностями - {len(self.hypothesisFactor.keys())}.}}")
        return self