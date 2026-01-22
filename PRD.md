# Investment/Net Worth Calculator - PRD

## 1. Project Overview
A personal finance visualization and projection app to calculate net worth trajectory and estimate future wealth at target ages based on current salary, investments, 401k, and HSA contributions.

**Primary Goal:** Help understand long-term wealth accumulation and visualize how current financial decisions impact future net worth.

---

## 2. MVP Scope

### In Scope:
- Personal profile management (create, save, load)
- Net worth calculation engine with investment projections
- Multiple scenario support (different return rates, salary raises)
- Net worth growth curve visualization
- Projection to target ages (40, 50, 60)
- Local JSON-based data storage

### Out of Scope (Future Versions):
- Mortgage/car loan scenario modeling
- Asset allocation breakdown charts
- Comparison charts between multiple profiles
- Advanced tax calculations
- Robinhood/401k/HSA API integration
- Mobile app
- Multi-user support

---

## 3. Core Features

### 3.1 User Profile Input
Users enter the following information:
- **Personal Info**
  - Full name
  - Date of birth
  - Current age (auto-calculated)

- **Income & Growth**
  - Current annual salary
  - Annual raise percentage (default: 0%)

- **Investment Data**
  - Total Robinhood investments (stocks + crypto combined)
  - Annual Robinhood contribution amount
  - Current 401k balance
  - Annual 401k contribution amount
  - Employer 401k match percentage
  - Current HSA balance (if applicable)
  - Annual HSA contribution amount (if applicable)

- **Assumptions**
  - Average annual investment return rate (default: 10%)

### 3.2 Net Worth Calculation
**Formula for each year:**

**Year 0 (Partial Year until next birthday):**
```
Fraction = days_remaining / 365
Contributions = annual_contribution * fraction
Return = annual_return_rate * fraction
Growth = (balance + contributions) * (1 + return)
```

**Year 1+ (Full years):**
```
Net Worth = 401k Balance + HSA Balance + Robinhood Investments

Where:
- Salary grows by: salary * (1 + annual_raise%) [used for 401k/HSA contribution calculations]
- 401k Balance grows by: (previous_balance + annual_contribution + employer_match) * (1 + return_rate%)
- HSA Balance grows by: (previous_balance + annual_contribution) * (1 + return_rate%)
- Robinhood grows by: (previous_balance + annual_contribution) * (1 + return_rate%)
```

**Example:**
- Today: Jan 22, 2026 (Age 28)
- Birthday: Feb 27, 2026 (Age 29)
- Days remaining: ~36 days = 0.099 year fraction
- Year 0: Partial growth for 36 days at prorated return
- Year 1: Full growth from Feb 27, 2026 to Feb 26, 2027 (Age 29)
- Year 2+: Full years continuing from each birthday

**Key Assumptions:**
- Salary increases linearly (raise applied each year)
- 401k employer match calculated as: salary * employer_match_percentage
- All investments grow at the same constant annual return rate
- Projections align with birthday dates for accuracy
- No withdrawals, only contributions
- No inflation adjustment (optional future feature)

### 3.3 Projection Engine
- Calculate net worth from next birthday to age 70 (fixed cap)
- Year 0: Partial year calculation (pro-rata) until next birthday
- Year 1+: Full year calculations starting from next birthday
- Generate year-by-year projection data
- Display milestone ages (40, 50, 60, 65)
- Support scenario editing (adjust assumptions without saving to profile)
- Birthday-aligned projections for accuracy

### 3.4 Visualization
**Primary:** Net worth growth curve
- X-axis: Age
- Y-axis: Net worth ($)
- Line chart showing projection from current age to target ages
- Milestone markers at ages 40, 50, 60

### 3.5 Profile Management
- **Save Profile:** Store user data as JSON
- **Load Profile:** Retrieve saved profiles
- **Edit Profile:** Modify existing profile and save changes
- **List Profiles:** View all saved profiles

---

## 4. Technical Architecture

### 4.1 Tech Stack
| Layer | Technology |
|-------|-----------|
| **Frontend/UI** | Streamlit |
| **Backend/Logic** | Python 3.10+ |
| **Data Storage** | JSON (abstracted via Repository pattern) |
| **Visualization** | Plotly |
| **Data Validation** | Pydantic |
| **Dependency Management** | pipenv |

### 4.2 Project Structure
```
invest_cal/
├── Pipfile
├── Pipfile.lock
├── PRD.md
├── README.md
├── data/
│   └── profiles/               # Stores user profile JSON files
├── src/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   └── calculator.py       # Investment calculation logic
│   ├── data/
│   │   ├── __init__.py
│   │   ├── repository.py       # Abstract interface
│   │   └── json_repo.py        # JSON implementation
│   ├── models/
│   │   ├── __init__.py
│   │   └── profile.py          # Pydantic data models
│   └── ui/
│       ├── __init__.py
│       └── app.py              # Streamlit main application
└── main.py                     # Entry point (streamlit run main.py)
```

### 4.3 Data Models (Pydantic)

**UserProfile:**
```python
- name: str
- date_of_birth: date
- current_salary: float
- annual_raise_percentage: float
- robinhood_balance: float
- balance_401k: float
- contribution_401k: float
- employer_match_401k: float (percentage)
- balance_hsa: float (optional)
- contribution_hsa: float (optional)
- average_return_rate: float
- created_at: datetime
- updated_at: datetime
```

### 4.4 Repository Pattern (Data Abstraction)

**Abstract Interface (`repository.py`):**
```python
class ProfileRepository(ABC):
    def save(self, profile: UserProfile) -> None
    def load(self, profile_id: str) -> UserProfile
    def list_all(self) -> List[UserProfile]
    def delete(self, profile_id: str) -> None
    def update(self, profile: UserProfile) -> None
```

**JSON Implementation (`json_repo.py`):**
- Implements above interface
- Stores profiles in `data/profiles/` as JSON files
- Filename: `{profile_name}_{timestamp}.json`

**Future:** `mongo_repo.py` can implement same interface for MongoDB migration

---

## 5. User Workflows

### Workflow 1: Create & Save Profile
1. User opens app
2. Clicks "New Profile"
3. Fills in personal info, income, investments, and assumptions
4. Clicks "Save Profile"
5. Profile saved locally, confirmation shown

### Workflow 2: Load Existing Profile
1. User opens app
2. Clicks "Load Profile"
3. Selects from list of saved profiles
4. Profile data populated in UI
5. Can view projections or edit and re-save

### Workflow 3: View Projections & Scenario Analysis
1. Profile data loaded (new or existing)
2. System calculates net worth projection to age 70
3. Displays net worth growth curve chart with milestone markers
4. Shows key milestone values (at ages 40, 50, 60, 65)
5. User can adjust assumptions (salary, contributions, return rate, etc.) in expandable form
6. Projections recalculate in real-time
7. Changes are temporary (scenario mode) - not saved to profile

---

## 6. Success Criteria (MVP)

- [x] User can create and save a profile with all required inputs
- [x] User can load previously saved profiles
- [x] Net worth projections calculate correctly per formula
- [x] Net worth growth chart displays accurately
- [x] Milestone ages (40, 50, 60, 65) clearly marked on chart
- [x] Profile data persists across app sessions
- [x] All validation works (no negative inputs, valid dates, etc.)
- [x] App runs on `streamlit run main.py`
- [x] Projections capped at age 70
- [x] Robinhood includes annual contributions
- [x] Scenario editing available on projection page (temporary adjustments)
- [x] Net worth excludes salary (only investment accounts counted)

---

## 7. Non-Functional Requirements

- **Performance:** Projections calculate in <1 second
- **Data Safety:** Profiles backed up daily (future enhancement)
- **Maintainability:** Repository pattern allows DB swap without UI changes
- **Code Quality:** Type hints throughout, Pydantic validation
- **User Experience:** Clear error messages, intuitive forms

---

## 8. Future Enhancements (Post-MVP)

1. **Scenario Comparison**
   - Compare multiple profiles side-by-side
   - Save scenario as new profile for permanent storage

2. **Advanced Visualizations**
   - Asset allocation pie chart
   - Contribution breakdown by source
   - Comparison charts

3. **Mortgage/Loan Modeling**
   - Model impact of mortgage on net worth
   - Car loan scenarios
   - Savings rate impact

4. **Enhanced Data**
   - Robinhood API integration
   - 401k provider APIs
   - Multi-currency support

5. **Database Migration**
   - Move from JSON to MongoDB
   - User authentication
   - Cloud storage

6. **Advanced Calculations**
   - Tax impact modeling
   - Inflation adjustment
   - Different return rates per asset class
   - Roth vs Traditional 401k optimization

7. **Mobile App**
   - React Native or Flutter version

---

## 9. Dependencies (Pipfile)

```
python = "3.10"
streamlit
plotly
pydantic
python-dateutil
```

---

## 10. Definition of Done

- Code reviewed and tested
- All MVP features working as described
- Documentation complete
- No hardcoded values (all configurable)
- Error handling implemented
- Data validation working
