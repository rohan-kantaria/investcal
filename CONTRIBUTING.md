# Contributing to Investment Net Worth Calculator

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## Code of Conduct

- Be respectful and constructive
- Welcome diverse perspectives
- Focus on the code, not the person
- Help others learn and grow

## How to Contribute

### 1. Report a Bug

Found a bug? Please open an issue with:
- **Title:** Clear description of the bug
- **Description:** What happened vs what should happen
- **Steps to Reproduce:** How to recreate the issue
- **Environment:** Python version, OS, Streamlit version
- **Expected vs Actual:** What you expected vs what occurred

### 2. Suggest a Feature

Have an idea? Open an issue with:
- **Title:** Feature name
- **Description:** What the feature does and why it's useful
- **Use Case:** How would you use this feature?
- **Alternatives:** Other approaches considered
- **Related Issues:** Any similar requests

### 3. Submit Code

#### Setup Development Environment

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/invest_cal.git
cd invest_cal

# Create a feature branch
git checkout -b feature/your-feature-name

# Install development dependencies
pipenv install --dev

# Activate environment
pipenv shell
```

#### Make Your Changes

1. **Write clean code**
   - Follow PEP 8 style guide
   - Use type hints
   - Add docstrings to functions

2. **Test thoroughly**
   - Test happy path
   - Test edge cases
   - Test error handling
   - Run: `streamlit run main.py`

3. **Update documentation**
   - Update README.md if user-facing changes
   - Update PRD.md if feature spec changes
   - Add docstrings to new functions/classes

4. **Commit with clear messages**
   ```bash
   git add .
   git commit -m "Add feature: clear description of changes"
   ```

5. **Push and create Pull Request**
   ```bash
   git push origin feature/your-feature-name
   ```

#### Pull Request Guidelines

- **Title:** Clear, concise description
- **Description:** What changed and why
- **Testing:** How did you test this?
- **Breaking Changes:** Any backwards incompatible changes?
- **Related Issues:** Link to any related issues

Example PR description:
```
## Description
Added annual Robinhood contribution tracking to match 401k/HSA functionality.

## Changes
- Added `contribution_robinhood` field to UserProfile model
- Updated NetWorthCalculator to include contributions in growth formula
- Added Robinhood contribution input to UI form

## Testing
- Tested with profile containing $10k Robinhood + $5k annual contribution
- Verified growth formula: (balance + contribution) * (1 + return_rate)
- Checked chart updates correctly

## Closes
Fixes #42
```

## Code Standards

### Python Style
- Follow [PEP 8](https://pep8.org/)
- Line length: 100 characters
- Use type hints on all functions
- Use docstrings with Google style

### Example Function
```python
def calculate_compound_growth(
    principal: float,
    annual_contribution: float,
    years: int,
    return_rate: float
) -> float:
    """Calculate compound growth with annual contributions.
    
    Args:
        principal: Starting balance
        annual_contribution: Yearly contribution amount
        years: Number of years to calculate
        return_rate: Annual return rate (0.10 for 10%)
    
    Returns:
        Final balance after compound growth
        
    Raises:
        ValueError: If any input is negative
    """
    if any(x < 0 for x in [principal, annual_contribution, return_rate]):
        raise ValueError("Inputs must be non-negative")
    
    balance = principal
    for _ in range(years):
        balance = (balance + annual_contribution) * (1 + return_rate)
    
    return balance
```

### Pydantic Models
```python
from pydantic import BaseModel, Field, validator

class Investment(BaseModel):
    """Investment account data."""
    balance: float = Field(..., ge=0, description="Current balance")
    contribution: float = Field(default=0.0, ge=0, description="Annual contribution")
    
    @validator("balance")
    def validate_balance(cls, v):
        if v > 1_000_000_000:
            raise ValueError("Balance seems unrealistic")
        return v
```

## Areas Needing Help

- **Documentation** - Improve README, add examples
- **Testing** - Test edge cases, report bugs
- **Features** - See Roadmap section in README.md
- **Performance** - Optimize slow functions
- **UI/UX** - Improve Streamlit interface
- **Examples** - Create example profiles and scenarios

## Development Tips

### Running the App
```bash
streamlit run main.py
```
App opens at http://localhost:8501

### Debugging
```bash
# Add print statements or use Python debugger
import pdb
pdb.set_trace()

# Or use logging
import logging
logging.debug("Variable value: %s", variable)
```

### Testing Changes
1. Create a test profile with known values
2. Verify calculations manually
3. Check charts render correctly
4. Test edge cases (0% raise, 0% return, etc.)

## Project Structure

```
invest_cal/
├── src/core/calculator.py      # Calculation logic
├── src/data/                   # Data persistence layer
├── src/models/profile.py       # Data models
├── src/ui/app.py              # Streamlit interface
├── tests/                      # Unit tests (future)
├── PRD.md                      # Feature specifications
├── PROGRESS.md                 # Development status
└── README.md                   # User guide
```

## Review Process

1. **Automated Checks**
   - Code is syntactically correct
   - No obvious issues

2. **Code Review**
   - At least one maintainer reviews
   - Feedback provided for changes
   - Discussion of approach/design

3. **Approval & Merge**
   - Approved by maintainer
   - Merged to main branch

## Questions?

- Check existing issues/discussions
- Read PRD.md for feature specs
- Review PROGRESS.md for status
- Open a new discussion

---

**Thank you for contributing!** 🎉

Even small contributions (typos, comments, bug reports) help improve the project.
