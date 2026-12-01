from math import isclose
from pathlib import Path

import formulas
import pytest
from openpyxl import load_workbook


WORKBOOK_PATH = Path(__file__).parents[2] / "PagaFacil_Financial_Model.xlsx"
WORKBOOK_NAME = WORKBOOK_PATH.name


def _output_key(sheet: str, cell: str) -> str:
    return f"'[{WORKBOOK_NAME}]{sheet.upper()}'!{cell}"


@pytest.fixture(scope="module")
def evaluated_workbook():
    workbook = load_workbook(WORKBOOK_PATH, data_only=False)
    formula_cells = [
        cell
        for sheet in workbook
        for row in sheet.iter_rows()
        for cell in row
        if cell.data_type == "f"
    ]
    output_keys = [
        _output_key(cell.parent.title, cell.coordinate) for cell in formula_cells
    ]
    model = formulas.ExcelModel().loads(str(WORKBOOK_PATH)).finish()
    solution = model.calculate(outputs=output_keys)
    return workbook, formula_cells, output_keys, solution


def _value(solution, sheet: str, cell: str):
    return solution[_output_key(sheet, cell)].value[0, 0]


def test_all_workbook_formulas_evaluate_without_errors(evaluated_workbook):
    _, formula_cells, output_keys, solution = evaluated_workbook

    assert len(formula_cells) == 528
    assert all(key in solution for key in output_keys)
    errors = [
        f"{cell.parent.title}!{cell.coordinate}: {type(solution[key].value[0, 0]).__name__}"
        for cell, key in zip(formula_cells, output_keys)
        if isinstance(solution[key].value[0, 0], formulas.XlError)
    ]
    assert not errors, "\n".join(errors)


def test_current_unit_economics_and_budget_inputs(evaluated_workbook):
    workbook, _, _, solution = evaluated_workbook
    inputs = workbook["Inputs"]

    assert inputs["B8"].value == 2200
    assert inputs["B11"].value == 0.06
    assert inputs["B12"].value == 2
    assert inputs["B13"].value == 4
    assert inputs["B18"].value == 0.1131
    assert inputs["B21"].value == 0.8
    assert inputs["B25"].value == 0
    assert inputs["B26"].value == 19.7268
    assert inputs["B51"].value == 1

    expected_unit_values = {
        "B25": 577.5,
        "B26": 132,
        "B27": 709.5,
        "B28": -64.2421267,
        "B29": -248.82,
        "B30": -35.6,
        "B31": 0,
        "B33": 360.8378733,
        "B59": 2886.7029867,
    }
    for cell, expected in expected_unit_values.items():
        assert isclose(_value(solution, "P&L", cell), expected, abs_tol=0.01)
    assert isclose(
        _value(solution, "Customers", "C25"), 101.5569344, abs_tol=0.01
    )


def test_customer_funnel_marks_activation_as_optimistic(evaluated_workbook):
    workbook, _, _, solution = evaluated_workbook

    assert workbook["Inputs"]["B48"].value == 0.082
    assert workbook["Inputs"]["B49"].value == 0.8
    assert workbook["Inputs"]["B51"].value == 1
    assert isclose(_value(solution, "Customers", "C14"), 5871.71, abs_tol=0.01)
    assert isclose(_value(solution, "Customers", "C15"), 481.48, abs_tol=0.01)
    assert isclose(_value(solution, "Customers", "C16"), 385.18, abs_tol=0.1)
    assert isclose(_value(solution, "Customers", "C17"), 385.18, abs_tol=0.1)
    assert "optimistic" in workbook["Inputs"]["H51"].value.lower()


def test_annual_pnl_break_even_and_cash_flow(evaluated_workbook):
    _, _, _, solution = evaluated_workbook

    expected_ebitda = [-359851.80, -1622.63, 18004.54, 326802.91, 422049.59]
    expected_break_even = [1922.48, 1622.88, 2493.63, 2556.51, 2617.12]
    expected_cash_flow = [-384398.32, -28623.80, -11696.75, 294131.50, 289042.77]
    for column, ebitda, break_even, cash_flow in zip(
        "CDEFG", expected_ebitda, expected_break_even, expected_cash_flow
    ):
        assert isclose(_value(solution, "P&L", f"{column}46"), ebitda, abs_tol=0.01)
        assert isclose(_value(solution, "P&L", f"{column}54"), break_even, abs_tol=0.01)
        assert isclose(_value(solution, "P&L", f"{column}70"), cash_flow, abs_tol=0.01)

    assert isclose(_value(solution, "P&L", "B72"), 424718.87, abs_tol=0.01)
    assert isclose(_value(solution, "Valuation", "B8"), 550000, abs_tol=0.01)


def test_interest_and_cash_loss_follow_the_origination_calendar(evaluated_workbook):
    _, _, _, solution = evaluated_workbook

    assert isclose(_value(solution, "P&L", "C77"), 13 / 14, abs_tol=0.000001)
    assert isclose(_value(solution, "P&L", "D78"), 1 / 14, abs_tol=0.000001)
    assert isclose(_value(solution, "P&L", "C79"), 5 / 6, abs_tol=0.000001)
    assert isclose(_value(solution, "P&L", "D80"), 1 / 6, abs_tol=0.000001)
