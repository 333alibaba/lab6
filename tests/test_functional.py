import pytest
from src.manager import Manager
from src.models import Parameters

def test_settlement_data_integrity():
    parameters = Parameters()
    manager = Manager(parameters)
    apartment_key = 'apart-polanka' 
    year = 2024
    month = 1
    
    costs = manager.get_apartment_costs(apartment_key, year, month)
    total_costs = sum(costs) if isinstance(costs, list) else costs

    settlement = manager.get_settlement(apartment_key, year,month)

    tenants_settlements = manager.create_tenants_settlements(settlement)

    total_tenants_due = sum(tenant.total_due_pln for tenant in tenants_settlements)
    
    assert total_tenants_due == pytest.approx(total_costs, rel=1e-2)

def test_get_debtors():
    parameters = Parameters()
    manager = Manager(parameters)
    
    apartment_key = 'apart-polanka'
    year = 2024
    month = 1
    debtors = manager.get_debtors(apartment_key, year, month)
    
    assert isinstance(debtors, list)
    for debtor in debtors:
        assert debtor['total_paid'] < debtor['total_due']