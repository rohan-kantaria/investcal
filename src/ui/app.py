"""Investment Calculator - Streamlit Main Application"""

import streamlit as st
from datetime import date
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.data.json_repo import JSONProfileRepository
from src.models.profile import UserProfile
from src.core.calculator import NetWorthCalculator
import plotly.graph_objects as go


# Page configuration
st.set_page_config(
    page_title="Investment Calculator",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if "repository" not in st.session_state:
    st.session_state.repository = JSONProfileRepository("data/profiles")

if "current_profile" not in st.session_state:
    st.session_state.current_profile = None

if "current_profile_id" not in st.session_state:
    st.session_state.current_profile_id = None


def main():
    """Main application entry point"""

    # Sidebar navigation
    with st.sidebar:
        st.title("Investment Calculator")
        st.markdown("---")

        page = st.radio(
            "Navigation",
            options=["New Profile", "Load Profile", "View Projection"],
            index=0,
        )

    # Main content
    st.header("💰 Investment & Net Worth Calculator")
    st.markdown("Plan your financial future with projection analysis")

    if page == "New Profile":
        show_new_profile_page()
    elif page == "Load Profile":
        show_load_profile_page()
    elif page == "View Projection":
        show_projection_page()


def show_new_profile_page():
    """Display new profile creation page"""
    st.subheader("Create New Profile")
    st.markdown("Enter your personal and financial information to get started")

    with st.form("new_profile_form"):
        col1, col2 = st.columns(2)

        # Personal Information
        with col1:
            st.markdown("### Personal Information")
            name = st.text_input("Full Name", placeholder="John Doe")
            dob = st.date_input("Date of Birth", value=date(1990, 1, 1))

        # Income & Growth
        with col2:
            st.markdown("### Income & Growth")
            salary = st.number_input(
                "Current Annual Salary ($)", min_value=0.0, value=100000.0
            )
            raise_pct = (
                st.slider(
                    "Annual Raise (%)",
                    min_value=0.0,
                    max_value=10.0,
                    value=0.0,
                    step=0.5,
                )
                / 100
            )

        # Investments
        st.markdown("### Investments")
        col1, col2, col3 = st.columns(3)

        with col1:
            robinhood = st.number_input(
                "Robinhood Balance ($)", min_value=0.0, value=0.0
            )
            contribution_robinhood = st.number_input(
                "Annual Robinhood Contribution ($)", min_value=0.0, value=0.0
            )

        # 401k
        with col2:
            balance_401k = st.number_input("401k Balance ($)", min_value=0.0, value=0.0)
            contribution_401k = st.number_input(
                "Annual 401k Contribution ($)", min_value=0.0, value=0.0
            )

        with col3:
            employer_match_401k = (
                st.slider(
                    "Employer 401k Match (%)",
                    min_value=0.0,
                    max_value=10.0,
                    value=0.0,
                    step=0.5,
                )
                / 100
            )

        # HSA
        st.markdown("### HSA (Optional)")
        col1, col2 = st.columns(2)

        with col1:
            balance_hsa = st.number_input("HSA Balance ($)", min_value=0.0, value=0.0)

        with col2:
            contribution_hsa = st.number_input(
                "Annual HSA Contribution ($)", min_value=0.0, value=0.0
            )

        # Assumptions
        st.markdown("### Assumptions")
        return_rate = (
            st.slider(
                "Average Annual Return Rate (%)",
                min_value=0.0,
                max_value=30.0,
                value=10.0,
                step=0.5,
            )
            / 100
        )

        # Submit button
        submitted = st.form_submit_button("Save Profile", use_container_width=True)

        if submitted:
            try:
                # Create profile
                profile = UserProfile(
                    name=name,
                    date_of_birth=dob,
                    current_salary=salary,
                    annual_raise_percentage=raise_pct,
                    robinhood_balance=robinhood,
                    contribution_robinhood=contribution_robinhood,
                    balance_401k=balance_401k,
                    contribution_401k=contribution_401k,
                    employer_match_401k=employer_match_401k,
                    balance_hsa=balance_hsa,
                    contribution_hsa=contribution_hsa,
                    average_return_rate=return_rate,
                )

                # Save to repository
                profile_id = st.session_state.repository.save(profile)
                st.session_state.current_profile = profile
                st.session_state.current_profile_id = profile_id

                st.success(f"Profile '{name}' saved successfully!")
                st.balloons()

            except ValueError as e:
                st.error(f"Error: {str(e)}")
            except Exception as e:
                st.error(f"An unexpected error occurred: {str(e)}")


def show_load_profile_page():
    """Display load profile page"""
    st.subheader("Load Existing Profile")

    try:
        # Get all profiles
        profiles = st.session_state.repository.list_all()

        if not profiles:
            st.info("No saved profiles found. Create one first!")
            return

        # Create profile list for selection
        profile_options = {p.name: p for p in profiles}
        profile_names = list(profile_options.keys())

        # Select profile
        selected_name = st.selectbox("Select a profile:", profile_names)

        if selected_name:
            selected_profile = profile_options[selected_name]

            # Display profile info
            col1, col2 = st.columns(2)

            with col1:
                st.markdown("### Profile Information")
                st.write(f"**Name:** {selected_profile.name}")
                st.write(f"**Age:** {selected_profile.get_current_age()}")
                st.write(
                    f"**Current Net Worth:** ${selected_profile.get_current_net_worth():,.2f}"
                )

            with col2:
                st.markdown("### Financial Info")
                st.write(f"**Salary:** ${selected_profile.current_salary:,.2f}")
                st.write(
                    f"**Annual Raise:** {selected_profile.annual_raise_percentage*100:.1f}%"
                )
                st.write(
                    f"**Return Rate:** {selected_profile.average_return_rate*100:.1f}%"
                )

            # Load and Edit buttons
            col1, col2, col3 = st.columns(3)

            with col1:
                if st.button("Load Profile", key="load_btn", use_container_width=True):
                    st.session_state.current_profile = selected_profile
                    # Find profile ID
                    for profile in profiles:
                        if profile.name == selected_name:
                            st.session_state.current_profile_id = profile.profile_id
                    st.success(
                        "Profile loaded! Go to 'View Projection' to see your projections."
                    )

            with col2:
                if st.button(
                    "Delete Profile", key="delete_btn", use_container_width=True
                ):
                    if selected_profile.profile_id:
                        st.session_state.repository.delete(selected_profile.profile_id)
                        st.success("Profile deleted!")
                        st.rerun()

    except Exception as e:
        st.error(f"Error loading profiles: {str(e)}")


def show_projection_page():
    """Display projection and visualization page with scenario editing"""
    st.subheader("Net Worth Projection & Scenario Analysis")

    if st.session_state.current_profile is None:
        st.info("Please create or load a profile first")
        return

    profile = st.session_state.current_profile

    # Display profile header
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Current Age", profile.get_current_age())

    with col2:
        st.metric("Current Net Worth", f"${profile.get_current_net_worth():,.0f}")

    with col3:
        st.metric("Current Salary", f"${profile.current_salary:,.0f}")

    st.markdown("---")

    # Add scenario editing section
    st.markdown("### Adjust Assumptions for Different Scenarios")

    with st.expander("Edit Financial Assumptions", expanded=False):
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("**Income & Growth**")
            profile.current_salary = st.number_input(
                "Current Salary", min_value=0.0, value=profile.current_salary
            )
            profile.annual_raise_percentage = (
                st.slider(
                    "Annual Raise %",
                    min_value=0.0,
                    max_value=10.0,
                    value=profile.annual_raise_percentage * 100,
                    step=0.5,
                )
                / 100
            )

            st.markdown("**Investment Contributions**")
            profile.contribution_robinhood = st.number_input(
                "Annual Robinhood Contribution",
                min_value=0.0,
                value=profile.contribution_robinhood,
            )
            profile.contribution_401k = st.number_input(
                "Annual 401k Contribution",
                min_value=0.0,
                value=profile.contribution_401k,
            )

        with col2:
            st.markdown("**Current Balances**")
            profile.robinhood_balance = st.number_input(
                "Robinhood Balance", min_value=0.0, value=profile.robinhood_balance
            )
            profile.balance_401k = st.number_input(
                "401k Balance", min_value=0.0, value=profile.balance_401k
            )
            profile.balance_hsa = st.number_input(
                "HSA Balance", min_value=0.0, value=profile.balance_hsa
            )

            st.markdown("**Assumptions**")
            profile.average_return_rate = (
                st.slider(
                    "Average Return Rate %",
                    min_value=0.0,
                    max_value=30.0,
                    value=profile.average_return_rate * 100,
                    step=0.5,
                )
                / 100
            )
            profile.employer_match_401k = (
                st.slider(
                    "Employer 401k Match %",
                    min_value=0.0,
                    max_value=10.0,
                    value=profile.employer_match_401k * 100,
                    step=0.5,
                )
                / 100
            )

    # Calculate projection
    calculator = NetWorthCalculator(profile)

    try:
        # Get full projection
        projections = calculator.calculate_yearly_projection()

        # Create chart data
        ages = [p.age for p in projections]
        net_worths = [p.total_net_worth for p in projections]

        # Create figure
        fig = go.Figure()

        # Add main line
        fig.add_trace(
            go.Scatter(
                x=ages,
                y=net_worths,
                mode="lines",
                name="Net Worth",
                line=dict(color="#1f77b4", width=3),
                hovertemplate="<b>Age %{x}</b><br>Net Worth: $%{y:,.0f}<extra></extra>",
            )
        )

        # Add milestone markers
        milestones = calculator.get_milestone_projections()
        milestone_ages = []
        milestone_values = []

        for age in sorted(milestones.keys()):
            milestone_ages.append(age)
            milestone_values.append(milestones[age].total_net_worth)

        fig.add_trace(
            go.Scatter(
                x=milestone_ages,
                y=milestone_values,
                mode="markers",
                name="Milestones",
                marker=dict(size=12, color="#ff7f0e", symbol="diamond"),
                hovertemplate="<b>Age %{x} (Milestone)</b><br>Net Worth: $%{y:,.0f}<extra></extra>",
            )
        )

        # Update layout
        fig.update_layout(
            title=f"Net Worth Projection: {profile.name}",
            xaxis_title="Age",
            yaxis_title="Net Worth ($)",
            hovermode="x unified",
            height=500,
            template="plotly_white",
            yaxis=dict(tickformat="$,.0f"),
        )

        st.plotly_chart(fig, use_container_width=True)

        # Display milestone values
        st.markdown("### Milestone Net Worth")

        milestone_cols = st.columns(len(milestones))
        for idx, (age, projection) in enumerate(sorted(milestones.items())):
            with milestone_cols[idx]:
                st.metric(f"Age {age}", f"${projection.total_net_worth:,.0f}")

        # Display detailed breakdown
        st.markdown("### Year-by-Year Breakdown (First 10 Years)")

        years_to_show = projections[:11]

        breakdown_data = []
        for proj in years_to_show:
            breakdown_data.append(
                {
                    "Age": proj.age,
                    "Salary": f"${proj.salary:,.0f}",
                    "401k": f"${proj.balance_401k:,.0f}",
                    "HSA": f"${proj.balance_hsa:,.0f}",
                    "Robinhood": f"${proj.robinhood_balance:,.0f}",
                    "Total Net Worth": f"${proj.total_net_worth:,.0f}",
                }
            )

        st.dataframe(breakdown_data, use_container_width=True)

    except Exception as e:
        st.error(f"Error calculating projections: {str(e)}")


if __name__ == "__main__":
    main()
