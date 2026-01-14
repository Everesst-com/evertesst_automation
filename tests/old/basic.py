import pytest
import secrets

from resources.utils.date_helpers import get_date
from libraries.factory import BuilderFactory
from resources.test_helpers import create_base_setup


@pytest.mark.asyncio
async def test_basic_white_collar(client):
    """Test basic white collar employee with company car."""
    _, setup, _ = await create_base_setup(
        client,
        prefix="tst",
        with_company_car=True,
        company_car_ess_reference=f"wtst{secrets.token_hex(2)}-car1",
        fuel_type="ELECTRIC",
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"


@pytest.mark.asyncio
async def test_basic_blue_collar(client):
    """Test basic blue collar employee."""
    factory, setup, _ = await create_base_setup(
        client,
        prefix="tst",
        nature_of_work="BLUE_COLLAR",
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"


@pytest.mark.asyncio
async def test_basic_white_collar_student(client):
    """Test white collar student employee."""
    start_date = get_date(month=7, day=1)
    end_date = get_date(month=7, day=31)
    company_start_date = get_date(month=1, day=1)
    company_end_date = ""
    
    factory, setup, _ = await create_base_setup(
        client,
        prefix="wstst",
        start_date=start_date,
        end_date=end_date,
        wage_validation_end_date=end_date,
        company_start_date=company_start_date,
        company_end_date=company_end_date,
        is_student=True,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"


@pytest.mark.asyncio
async def test_basic_blue_collar_student(client):
    """Test blue collar student employee."""
    start_date = get_date(month=8, day=1)
    end_date = get_date(month=8, day=31)
    company_start_date = get_date(month=1, day=1)
    company_end_date = ""
    
    factory, setup, _ = await create_base_setup(
        client,
        prefix="bstst",
        start_date=start_date,
        end_date=end_date,
        wage_validation_end_date=end_date,
        company_start_date=company_start_date,
        company_end_date=company_end_date,
        nature_of_work="BLUE_COLLAR",
        is_student=True,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"


@pytest.mark.asyncio
async def test_basic_managing_director(client):
    """Test managing director with company car."""
    _, setup, _ = await create_base_setup(
        client,
        prefix="mdtst",
        agreement_type="managing_director",
        with_company_car=True,
        company_car_ess_reference=f"mdtst{secrets.token_hex(2)}-car1",
        fuel_type="DIESEL",
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"


@pytest.mark.asyncio
async def test_basic_white_collar_scale(client):
    """Test white collar employee with wage scale."""
    _, setup, _ = await create_base_setup(
        client,
        prefix="tst",
        wage_category_name="D",
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"


@pytest.mark.asyncio
@pytest.mark.skip(reason="Feature flag flexi worker not enabled")
async def test_basic_white_collar_flexi(client):
    """Test white collar flexi worker."""
    start_date = get_date(month=7, day=1)
    end_date = get_date(month=7, day=31)
    
    factory, setup, _ = await create_base_setup(
        client,
        prefix="wstst",
        start_date=start_date,
        end_date=end_date,
        wage_validation_end_date=end_date,
        is_flexi=True,
    )
    
    assert setup["wage_validation"]["total_calculations"] > 0
    assert setup["wage_validation"]["valid"]
    assert setup["wage_validation"]["finalization_status"] == "NOT_VALIDATED"