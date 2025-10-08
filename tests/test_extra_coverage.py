import pytest
from decimal import Decimal
from app.calculation import Calculation
from app.calculator_memento import CalculatorMemento
from app.history import LoggingObserver, AutoSaveObserver
from app.calculator import Calculator
from app.operations import OperationFactory
from app.exceptions import OperationError, ValidationError


# Added seperate file for extra coverage and cases

#  Calculation 

def test_calculation_equality_and_repr():
    a = Calculation("Addition", Decimal(2), Decimal(3))
    b = Calculation("Addition", Decimal(2), Decimal(3))
    assert a == b
    assert "Addition" in repr(a)
    assert "2" in str(a)

def test_format_result_precision():
    calc = Calculation("Division", Decimal(1), Decimal(3))
    formatted = calc.format_result(4)
    assert isinstance(formatted, str)

# Memento

def test_memento_to_and_from_dict():
    calc = Calculation("Addition", Decimal(1), Decimal(2))
    memento = CalculatorMemento([calc])
    data = memento.to_dict()
    restored = CalculatorMemento.from_dict(data)
    assert isinstance(restored.history[0], Calculation)

#  History Observers 

def test_logging_observer_update_none_raises():
    obs = LoggingObserver()
    with pytest.raises(AttributeError):
        obs.update(None)

def test_autosave_observer_requires_attrs():
    class Dummy: pass
    with pytest.raises(TypeError):
        AutoSaveObserver(Dummy())

def test_autosave_observer_triggers_save(tmp_path):
    class DummyCalc:
        def __init__(self):
            self.saved = False
            self.config = type("cfg", (), {"auto_save": True})
        def save_history(self):
            self.saved = True
    dummy = DummyCalc()
    obs = AutoSaveObserver(dummy)
    obs.update(Calculation("Addition", Decimal(1), Decimal(2)))
    assert dummy.saved is True

#  Calculator Core 

def test_undo_and_redo_empty_return_false():
    calc = Calculator()
    assert calc.undo() is False
    assert calc.redo() is False

def test_clear_history_resets_all():
    calc = Calculator()
    calc.history.append(Calculation("Addition", Decimal(1), Decimal(2)))
    calc.clear_history()
    assert calc.history == []
    assert calc.undo_stack == []
    assert calc.redo_stack == []

def test_save_and_load_empty_history(tmp_path):
    calc = Calculator()
    calc.config.base_dir = tmp_path
    calc.save_history()
    calc.load_history()
    assert calc.show_history() == []

def test_perform_operation_full_cycle():
    calc = Calculator()
    op = OperationFactory.create_operation("add")
    calc.set_operation(op)
    result = calc.perform_operation(2, 3)
    assert result == Decimal(5)
    assert len(calc.history) >= 1

def test_perform_operation_without_operation_raises():
    calc = Calculator()
    with pytest.raises(OperationError):
        calc.perform_operation(1, 1)



#  Extra Coverage for calculation.py 

def test_calculation_invalid_operation_raises():
    with pytest.raises(OperationError):
        Calculation("NotRealOp", Decimal(1), Decimal(2))


def test_from_dict_invalid_data_raises():
    bad_data = {
        "operation": "Addition",
        "operand1": "not_number",
        "operand2": "2",
        "timestamp": "bad-timestamp",
        "result": "broken"
    }
    with pytest.raises(OperationError):
        Calculation.from_dict(bad_data)

#  Extra Coverage for calculator.py 

def test_perform_operation_validation_error(monkeypatch):
    calc = Calculator()


    monkeypatch.setattr(
        "app.input_validators.InputValidator.validate_number",
        lambda a, c: (_ for _ in ()).throw(ValidationError("bad input"))
    )

    calc.set_operation(OperationFactory.create_operation("add"))

    with pytest.raises(ValidationError):
        calc.perform_operation("x", "y")


def test_perform_operation_generic_error(monkeypatch):
    calc = Calculator()
    calc.set_operation(OperationFactory.create_operation("add"))

    monkeypatch.setattr(calc.operation_strategy, "execute",
                        lambda a, b: (_ for _ in ()).throw(Exception("boom")))

    with pytest.raises(OperationError):
        calc.perform_operation(1, 2)
