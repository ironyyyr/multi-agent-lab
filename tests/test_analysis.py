import uuid

import pytest
from pydantic import ValidationError

from multi_agent_lab.models import analysis


def test_analysis_request_valid():
    analysis_request = analysis.AnalysisRequest(
        testId=uuid.uuid4(),
        testDefect='123',
        testMetrics={'cpu':'asd.ht', 'memory':'asd.ht'}
    )

    assert analysis_request.testDefect == '123'
    assert analysis_request.testMetrics['cpu'] == 'asd.ht'

def test_analysis_request_invalid_uuid():
    with pytest.raises(ValidationError):
        analysis_request = analysis.AnalysisRequest(
            testId='123',
            testDefect='123',
            testMetrics={'cpu':'asd.ht', 'memory':'asd.ht'}
        )

def test_analysis_request_invalid_no_defect():
    with pytest.raises(ValidationError):
        analysis_request = analysis.AnalysisRequest(
            testId=uuid.uuid4(),
            testMetrics={'cpu': 'asd.ht', 'memory': 'asd.ht'}
        )

def test_analysis_request_invalid_incorrect_defect_type():
    with pytest.raises(ValidationError):
        analysis_request = analysis.AnalysisRequest(
            testId=uuid.uuid4(),
            testDefect={},
            testMetrics={'cpu': 'asd.ht', 'memory': 'asd.ht'}
        )

def test_analysis_request_invalid_empty_type():
    with pytest.raises(ValidationError):
        analysis_request = analysis.AnalysisRequest(
            testId=uuid.uuid4(),
            testDefect="",
            testMetrics={'cpu': 'asd.ht', 'memory': 'asd.ht'}
        )

def test_analysis_request_invalid_none_defect():
    with pytest.raises(ValidationError):
        analysis_request = analysis.AnalysisRequest(
            testId=uuid.uuid4(),
            testDefect=None,
            testMetrics={'cpu': 'asd.ht', 'memory': 'asd.ht'}
        )

def test_analysis_response_valid():
    analysis_response = analysis.AnalysisResponse(
        testId=uuid.uuid4(),
        defectHypothesis={'cpu':['123', '234'], 'ram':['123']},
        hypothesisFactor={'cpu': analysis.Probability(
            factorImpact=1
        ), 'ram': analysis.Probability(
            factorImpact=0
        )}
    )

def test_analysis_response_invalid_uuid():
    with pytest.raises(ValidationError):
        analysis_response = analysis.AnalysisResponse(
            testId='123',
            defectHypothesis={'cpu': ['123', '234'], 'ram': ['123']},
            hypothesisFactor={
                'cpu': analysis.Probability(factorImpact=1),
                'ram': analysis.Probability(factorImpact=0.5)
            }
        )

@pytest.mark.parametrize(
    "factor_impact",
    [-0.1, 1.1]
)
def test_probability_invalid(factor_impact):
    with pytest.raises(ValidationError):
        probability = analysis.Probability(
            factorImpact=factor_impact
        )

def test_validate_same_dictionaries_set_invalid():
    with pytest.raises(ValidationError):
        analysis_response = analysis.AnalysisResponse(
            testId=uuid.uuid4(),
            defectHypothesis={'cpu': ['123', '234'], 'ram': ['123']},
            hypothesisFactor={'cpu': analysis.Probability(factorImpact=1)}
        )