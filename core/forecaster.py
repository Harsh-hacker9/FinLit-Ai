import numpy as np
import pandas as pd
from utils.config import DEFAULT_RETURN_RATE, INFLATION_RATE

def project_savings(monthly_savings: float, years: int,
                    annual_return: float = DEFAULT_RETURN_RATE,
                    inflation: float = INFLATION_RATE) -> pd.DataFrame:
    """
    Returns DataFrame with yearly balance, real balance, etc.
    """
    months = years * 12
    monthly_rate = annual_return / 12
    # Future value of a series (annuity formula)
    future_value_nominal = monthly_savings * (((1 + monthly_rate) ** months - 1) / monthly_rate)
    # Adjust for inflation (real purchasing power)
    inflation_factor = (1 + inflation) ** years
    future_value_real = future_value_nominal / inflation_factor

    # Generate yearly projection for chart
    timeline = np.arange(1, years + 1)
    yearly_nominal = [monthly_savings * 12 * ((1 + annual_return) ** y - 1) / annual_return for y in timeline]
    yearly_real = [val / ((1 + inflation) ** y) for y, val in zip(timeline, yearly_nominal)]

    df = pd.DataFrame({
        "Year": timeline,
        "Nominal Balance": yearly_nominal,
        "Real Balance (today's money)": yearly_real
    })
    summary = {
        "total_nominal": future_value_nominal,
        "total_real": future_value_real,
        "monthly_savings": monthly_savings,
        "years": years,
        "annual_return": annual_return,
        "inflation": inflation
    }
    return df, summary