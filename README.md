# Investment Net Worth Calculator 📈

A personal finance projection and visualization app to calculate net worth trajectory and estimate future wealth based on current salary, investments, 401k, and HSA contributions.

**Status:** ✅ MVP Complete with Enhancements | 100% Functional  
**Last Updated:** January 22, 2026

## Features

- **📊 Personal Profile Management** - Create and manage multiple investment profiles locally
- **📈 Net Worth Projections** - Calculate projections from current age to age 70 with year-by-year breakdown
- **🎨 Interactive Visualizations** - View net worth growth curves with milestone markers (ages 40, 50, 60, 65)
- **🎯 Scenario Analysis** - Adjust investment assumptions and instantly see recalculated projections
- **💾 Data Persistence** - Profiles saved locally as JSON for future sessions
- **🔍 Flexible Assumptions** - Customize salary, raises, returns, and annual contributions
- **🚀 Investment Tracking** - Track 401k, HSA, and Robinhood with annual contribution amounts
- **📱 Streamlit Interface** - Clean, intuitive web-based UI with no setup required

## Quick Start

### Prerequisites

- Python 3.10 or higher
- pipenv

### Installation

1. **Clone or navigate to project directory:**
```bash
cd path/to/invest_cal
```

2. **Install dependencies:**
```bash
pipenv install
```

This creates a virtual environment and installs all required packages:
- Streamlit (web UI)
- Plotly (interactive charts)
- Pydantic (data validation)
- python-dateutil (date utilities)

3. **Activate the environment:**
```bash
pipenv shell
```

### Running the App

```bash
streamlit run main.py
```

The app will open in your default browser at `http://localhost:8501`

## Usage

### 1. Create a New Profile

Click **"New Profile"** in the sidebar and enter:

- **Personal Information**
  - Full name
  - Date of birth

- **Income & Growth**
  - Current annual salary
  - Expected annual raise percentage (default: 0%)

- **Investments**
  - Robinhood balance (stocks + crypto combined)
  - 401k balance and annual contribution
  - Employer 401k match percentage
  - HSA balance and annual contribution (optional)

- **Assumptions**
  - Average annual investment return rate (default: 10%)

Click **"Save Profile"** to store locally.

### 2. Load an Existing Profile

Click **"Load Profile"** to:
- View all saved profiles
- See profile summary (age, net worth, salary)
- Load profile for viewing/editing
- Delete profile if needed

### 3. View Projections & Edit Scenarios

Click **"View Projection"** to see:

- **Interactive Chart** 
  - Net worth growth from current age to 70
  - Line shows yearly progression
  - Diamond markers indicate key milestone ages
  - Hover to see exact values

- **Milestone Values** 
  - Key net worth figures at ages 40, 50, 60, 65
  - Displayed as metric cards
  - Formatted as currency

- **Scenario Editor** (NEW!)
  - Click "Edit Financial Assumptions" to adjust:
    - Current salary & annual raise percentage
    - Investment contributions (401k, HSA, Robinhood)
    - Account balances
    - Average return rate
    - Employer 401k match
  - Projections update instantly as you adjust values
  - **Important:** Changes are temporary (scenario mode) - original profile remains unchanged
  - Perfect for comparing different financial strategies

- **Year-by-Year Breakdown** 
  - First 10 years of detailed data
  - Age, salary, 401k, HSA, Robinhood, total net worth
  - View trends in each component

## Calculation Formula

### Birthday-Aligned Projections

Projections start from your **next birthday** (not today), ensuring accurate age-aligned financial planning.

#### Year 0: Partial Year (Until Next Birthday)

```
Days Remaining = next_birthday - today
Year Fraction = days_remaining / 365
Contributions (pro-rated) = annual_contribution * year_fraction
Return Rate (pro-rated) = annual_return_rate * year_fraction

Growth Calculation:
  new_401k = (balance_401k + (contribution_401k * fraction) + (employer_match * fraction)) * (1 + prorated_return)
  new_hsa = (balance_hsa + (contribution_hsa * fraction)) * (1 + prorated_return)
  new_robinhood = (balance_robinhood + (contribution_robinhood * fraction)) * (1 + prorated_return)
```

#### Year 1+: Full Years (From Birthday to Birthday)

```
Salary Growth:
  new_salary = salary * (1 + annual_raise_percentage)
  [used for 401k employer match calculations]

401k Growth (includes employer match):
  new_401k = (balance_401k + contribution_401k + employer_match) * (1 + return_rate)
  where employer_match = salary * employer_match_percentage

HSA Growth:
  new_hsa = (balance_hsa + contribution_hsa) * (1 + return_rate)

Robinhood Growth (includes annual contributions):
  new_robinhood = (balance_robinhood + contribution_robinhood) * (1 + return_rate)

Total Net Worth (Investments Only):
  net_worth = 401k + hsa + robinhood
  [Note: Annual salary NOT included in net worth]
```

### Example: Birthday-Aligned Timeline

**Input:** Birthday Feb 27, 1997 | Today: Jan 22, 2026 (Age 28)
```
Next Birthday: Feb 27, 2026 (Age 29)
Days Remaining: 36 days
Year Fraction: 0.099

Year 0: Jan 22 - Feb 26, 2026 (partial, age 28)
  - Growth applied for 36 days at 10% * 0.099 = 0.99%
  - Contributions: 1% of annual amounts

Year 1: Feb 27, 2026 - Feb 26, 2027 (full, age 29)
  - Growth applied for full 365 days at 10%
  - Contributions: 100% of annual amounts

Year 2: Feb 27, 2027 - Feb 26, 2028 (full, age 30)
  - Continues birthday-to-birthday...
```

**Key Formula Features:**
- ✅ **Birthday-Aligned** - Projections align with actual birthday dates
- ✅ **Partial Year Accuracy** - No growth skipped, captures all days
- ✅ **Pro-rated Contributions** - Contributions match time period
- ✅ **Age 70 Cap** - Projections end exactly at age 70
- ✅ **Robinhood Contributions** - Annual contributions included in growth
- ✅ **Accurate Net Worth** - Only investment accounts counted, not annual salary

## Example Scenarios

### Conservative Profile
- Salary: $80,000 (0% raise)
- 401k: $50,000 (10% contribution, 0% employer match)
- Return rate: 5%

Result: At age 65, net worth ~$1.7M

### Moderate Profile
- Salary: $100,000 (3% raise)
- 401k: $100,000 (23.5% contribution, 5% employer match)
- Robinhood: $50,000
- Return rate: 10%

Result: At age 65, net worth ~$8.2M

### Aggressive Profile
- Salary: $150,000 (5% raise)
- 401k: $200,000 (23.5% contribution, 10% employer match)
- Robinhood: $100,000
- Return rate: 15%

Result: At age 65, net worth ~$93M

## Project Structure

```
invest_cal/
├── main.py                 # Entry point (streamlit run main.py)
├── Pipfile                 # Dependency management
├── PRD.md                  # Product requirements
├── PROGRESS.md             # Development progress
├── README.md               # This file
├── data/
│   └── profiles/           # User profile storage (JSON files)
└── src/
    ├── __init__.py
    ├── core/
    │   ├── __init__.py
    │   └── calculator.py   # Net worth calculation engine
    ├── data/
    │   ├── __init__.py
    │   ├── repository.py   # Abstract data interface
    │   └── json_repo.py    # JSON implementation
    ├── models/
    │   ├── __init__.py
    │   └── profile.py      # Pydantic data models
    └── ui/
        ├── __init__.py
        └── app.py          # Streamlit application
```

## Architecture

The app uses a **Repository Pattern** for data persistence, allowing easy migration to databases:

- **`repository.py`** - Abstract interface defining CRUD operations
- **`json_repo.py`** - JSON implementation (current)
- **`mongo_repo.py`** - MongoDB implementation (future)

All files implement the same interface, so swapping is seamless.

## Data Persistence

Profiles are stored as JSON files in `data/profiles/`:
- One file per profile
- Filename format: `{YYYYMMDD}_{HHMMSS}.json`
- Full profile data including all assumptions
- Preserves creation and update timestamps

## Assumptions & Limitations (MVP)

- **Projection Cap** - Projections end at age 70 (fixed)
- **No withdrawals** - Only contributions to 401k/HSA/Robinhood
- **Constant return rate** - Same rate for all investments
- **Linear salary growth** - Same raise percentage each year
- **No tax modeling** - Pre-tax values displayed
- **No inflation adjustment** - Future dollars, not inflation-adjusted
- **No external data** - Manual entry of balances (no API integration)
- **Local storage only** - Profiles stored in local JSON files

These limitations can be addressed in future versions (see roadmap below).

## 🗺️ Roadmap & Future Enhancements

### Phase 1: Enhanced Analysis (Planned)
- [ ] Compare multiple profiles side-by-side
- [ ] Save scenarios as separate profiles
- [ ] Export projections to CSV/PDF
- [ ] Asset allocation breakdown charts (pie/donut)

### Phase 2: Advanced Modeling (Planned)
- [ ] Tax impact calculations (traditional vs Roth)
- [ ] Mortgage/loan modeling impact on net worth
- [ ] Inflation adjustment for future dollars
- [ ] Multiple return rates per asset class

### Phase 3: Data Integration (Planned)
- [ ] Robinhood API integration
- [ ] 401k provider API integration
- [ ] Monthly/quarterly auto-sync of balances
- [ ] Real-time market data integration

### Phase 4: Backend & Scale (Planned)
- [ ] Database migration (MongoDB/PostgreSQL)
- [ ] User authentication & cloud sync
- [ ] Multi-user support
- [ ] Web deployment (Heroku/AWS/GCP)

### Phase 5: Client Apps (Planned)
- [ ] Mobile app (React Native/Flutter)
- [ ] Desktop app (Electron)
- [ ] API for third-party integrations

### Phase 6: Intelligence (Future)
- [ ] AI-powered recommendations
- [ ] Anomaly detection in spending/returns
- [ ] Automated rebalancing suggestions
- [ ] Financial goal tracking

## Troubleshooting

### App won't start
```bash
# Verify Python version
python --version  # Should be 3.10+

# Reinstall dependencies
pipenv install --force
```

### Profiles not saving
- Check `data/profiles/` directory exists
- Verify write permissions on directory
- Check disk space available

### Charts not displaying
- Ensure Plotly is installed: `pipenv install plotly`
- Clear browser cache
- Try a different browser

## Version History

### 1.0.0 - MVP Release (January 22, 2026) ✅
**Status:** Complete

**Core Features:**
- Personal profile management (CRUD operations)
- Net worth calculation engine
- Year-by-year projections to age 70
- Interactive Plotly charts with milestone markers
- Milestone tracking (ages 40, 50, 60, 65)
- JSON-based local data persistence
- Full Pydantic validation

**Enhancements (Post-MVP):**
- ✅ Robinhood annual contribution tracking
- ✅ Scenario editing on projection page (real-time recalculation)
- ✅ Age 70 projection cap (fixed endpoint)
- ✅ Accurate net worth calculation (excludes salary)

### 1.1.0 - Planned (Q2 2026)
- Multiple profile comparison
- Export to CSV/PDF
- Advanced charts (pie charts, breakdowns)

### 2.0.0 - Planned (Q3 2026)
- Tax impact modeling
- Mortgage/loan scenarios
- API integration framework

## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **UI/Frontend** | Streamlit | Web-based interface, rapid development |
| **Visualization** | Plotly | Interactive charts, no JavaScript required |
| **Backend** | Python 3.10+ | Calculation engine, business logic |
| **Data Validation** | Pydantic | Type safety, validation, error handling |
| **Dependency Management** | pipenv | Virtual environment, reproducible builds |
| **Data Storage** | JSON (local) | MVP persistence, easy to migrate to DB |

## Contributing

Contributions are welcome! Here's how you can help:

1. **Report Issues** - Found a bug? Open an issue with details
2. **Suggest Features** - Have an idea? Create a feature request
3. **Submit Code** - Fork, create a branch, commit, and open a pull request
4. **Improve Docs** - Help clarify or expand documentation
5. **Test Scenarios** - Try different financial scenarios and report edge cases

### Development Workflow
```bash
# Create a feature branch
git checkout -b feature/your-feature-name

# Make changes and test
streamlit run main.py

# Commit with clear messages
git commit -m "Add feature: description"

# Push and create pull request
git push origin feature/your-feature-name
```

### Code Standards
- Type hints on all functions
- Pydantic validation for data models
- Clear docstrings for classes/methods
- Test edge cases before submitting

## FAQ

**Q: How is this different from existing finance apps?**
A: This is a lightweight, open-source, local-first tool focused on net worth projections. No ads, no tracking, completely free.

**Q: Can I use this for multiple people?**
A: Yes! Create separate profiles for each person. Future versions will support cloud sync and multi-user accounts.

**Q: What if I don't have all the information?**
A: You can leave fields at defaults (0% raise, 10% return) and adjust later. Scenario editing lets you test different assumptions.

**Q: Is my data safe?**
A: Yes! Data is stored locally on your machine in JSON files. No internet connectivity required.

**Q: Can I export my projections?**
A: Currently you can screenshot or save the chart. CSV/PDF export is planned for v1.1.

**Q: How accurate are the projections?**
A: As accurate as your input assumptions. Results are mathematical projections based on constant growth rates, not predictions of actual market behavior.

**Q: Can I run this on a server/cloud?**
A: Yes! Streamlit can be deployed to Heroku, AWS, GCP, or your own server. See Streamlit deployment docs.

## Getting Help

- 📖 **Documentation** - See `PRD.md` for feature specs
- 📊 **Progress** - Check `PROGRESS.md` for development status  
- 🐛 **Issues** - Search GitHub issues or create a new one
- 💬 **Discussions** - Start a discussion for questions

## License

MIT License - See LICENSE file for details

**In summary:** You can use, modify, and distribute this project freely. Just give credit.

---

**Made with ❤️ by the Contributors**

If this project helped you understand your financial future, please give it a ⭐ star!

Have feedback? Open an issue or discussion on GitHub.

### 1.0.0 - MVP Release (January 22, 2026) ✅
**Status:** Complete

**Core Features:**
- Personal profile management (CRUD operations)
- Net worth calculation engine
- Year-by-year projections to age 70
- Interactive Plotly charts with milestone markers
- Milestone tracking (ages 40, 50, 60, 65)
- JSON-based local data persistence
- Full Pydantic validation

**Enhancements (Post-MVP):**
- ✅ Robinhood annual contribution tracking
- ✅ Scenario editing on projection page (real-time recalculation)
- ✅ Age 70 projection cap (fixed endpoint)
- ✅ Accurate net worth calculation (excludes salary)

### 1.1.0 - Planned (Q2 2026)
- Multiple profile comparison
- Export to CSV/PDF
- Advanced charts (pie charts, breakdowns)

### 2.0.0 - Planned (Q3 2026)
- Tax impact modeling
- Mortgage/loan scenarios
- API integration framework

## Tech Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **UI/Frontend** | Streamlit | Web-based interface, rapid development |
| **Visualization** | Plotly | Interactive charts, no JavaScript required |
| **Backend** | Python 3.10+ | Calculation engine, business logic |
| **Data Validation** | Pydantic | Type safety, validation, error handling |
| **Dependency Management** | pipenv | Virtual environment, reproducible builds |
| **Data Storage** | JSON (local) | MVP persistence, easy to migrate to DB |

## Development Setup

For contributors who want to modify or extend this project:

### Prerequisites
- Python 3.10+
- pipenv
- Git

### Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/invest_cal.git
cd invest_cal

# Install dependencies
pipenv install

# Activate environment
pipenv shell

# Run the app
streamlit run main.py
```

### Project Structure
```
invest_cal/
├── main.py                      # Entry point
├── Pipfile                      # Dependencies
├── README.md                    # This file
├── PRD.md                       # Product requirements
├── PROGRESS.md                  # Development progress
├── LAUNCH_SUMMARY.md            # Launch notes
├── data/
│   └── profiles/                # Saved profiles (JSON)
└── src/
    ├── core/
    │   └── calculator.py        # Net worth calculation logic
    ├── data/
    │   ├── repository.py        # Abstract data interface
    │   └── json_repo.py         # JSON implementation
    ├── models/
    │   └── profile.py           # Pydantic UserProfile model
    └── ui/
        └── app.py               # Streamlit UI pages
```

### Architecture Highlights
- **Repository Pattern** - Data layer abstraction allows easy migration to databases
- **Pydantic Models** - Type hints, validation, and serialization
- **Modular Design** - Separation of concerns (models → data → calc → UI)
- **Extensible** - Add new calculations, visualizations, or data sources easily
