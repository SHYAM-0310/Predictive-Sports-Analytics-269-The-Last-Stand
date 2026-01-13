import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import sys
import os

# Page config
st.set_page_config(
    page_title="#269-The Last Stand",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<h1 class="main-header">🏏 #269-The Last Stand</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">AI-Driven Cricket Momentum & Win Probability Engine</p>', unsafe_allow_html=True)

# Sidebar for match input
st.sidebar.header("🎯 Match Input")

# Match details
total_overs = st.sidebar.number_input("Total Overs", min_value=1, max_value=50, value=50, step=1)

col1, col2 = st.sidebar.columns(2)
with col1:
    current_score = st.sidebar.number_input("Current Score", min_value=0, value=150, step=1)
    wickets_lost = st.sidebar.number_input("Wickets Lost", min_value=0, max_value=10, value=3, step=1)

with col2:
    overs_completed = st.sidebar.number_input("Overs Completed", min_value=0.0, max_value=float(total_overs), value=min(25.0, float(total_overs)), step=0.1)
    innings_type = st.sidebar.selectbox("Innings", ["First Innings", "Second Innings"])

# Team details
batting_team = st.sidebar.text_input("Batting Team", value="Team A")
bowling_team = st.sidebar.text_input("Bowling Team", value="Team B")

# Target (for second innings)
target = None
if innings_type == "Second Innings":
    target = st.sidebar.number_input("Target", min_value=1, value=280, step=1)

# Dynamic match phase calculation
powerplay_end = min(10, total_overs * 0.2)
middle_end = total_overs * 0.8

if overs_completed <= powerplay_end:
    match_phase = "Powerplay"
elif overs_completed <= middle_end:
    match_phase = "Middle Overs"
else:
    match_phase = "Death Overs"

st.sidebar.write(f"**Match Phase:** {match_phase}")

# Calculate metrics
run_rate = current_score / max(overs_completed, 0.1)
wickets_remaining = 10 - wickets_lost
overs_remaining = total_overs - overs_completed

if innings_type == "Second Innings" and target:
    runs_needed = target - current_score
    required_run_rate = runs_needed / max(overs_remaining, 0.1) if overs_remaining > 0 else 0
else:
    runs_needed = 0
    required_run_rate = 0

# Analyze button
analyze_button = st.sidebar.button("🚀 Run Analysis", type="primary")

# Main content
if analyze_button or st.session_state.get('analyzed', False):
    st.session_state['analyzed'] = True
    
    # Dynamic par score calculation (even lower for higher probabilities)
    def get_par_score(overs):
        if overs == 50:
            return 260  # Much lower ODI par
        elif overs == 20:
            return 150  # Much lower T20 par
        elif overs >= 40:
            return overs * 5.2
        elif overs >= 30:
            return overs * 5.5
        else:
            return overs * 6.0
    
    # Professional cricket analysis algorithms
    def calculate_win_probability():
        if innings_type == "First Innings":
            par_score = get_par_score(total_overs)
            projected_total = current_score + (overs_remaining * run_rate * 0.9)
            
            # Very optimistic scoring assessment
            if projected_total >= par_score + 20:
                base_prob = 0.80
            elif projected_total >= par_score:
                base_prob = 0.70
            elif projected_total >= par_score - 15:
                base_prob = 0.60
            elif projected_total >= par_score - 30:
                base_prob = 0.55
            else:
                base_prob = 0.50
            
            # Almost no wicket penalty
            wicket_factor = max(0.95, 1 - (wickets_lost / 10) * 0.01)
            
            # Generous phase bonuses
            if match_phase == "Death Overs" and wickets_remaining >= 3:
                base_prob += 0.10
            elif match_phase == "Powerplay" and run_rate > 5:
                base_prob += 0.08
            elif match_phase == "Middle Overs" and wickets_lost <= 4:
                base_prob += 0.05
            
            # Run rate bonus
            if run_rate >= 6:
                base_prob += 0.05
            
            return max(0.45, min(0.90, base_prob * wicket_factor))
        else:
            if runs_needed <= 0:
                return 0.95
            if overs_remaining <= 0 or wickets_remaining <= 0:
                return 0.05
            
            # Very optimistic chase assessment
            if required_run_rate <= 4:
                base_prob = 0.90
            elif required_run_rate <= 6:
                base_prob = 0.80
            elif required_run_rate <= 8:
                base_prob = 0.70
            elif required_run_rate <= 10:
                base_prob = 0.55
            elif required_run_rate <= 12:
                base_prob = 0.35
            else:
                base_prob = 0.20
            
            wicket_factor = max(0.7, (wickets_remaining / 10) ** 0.1)
            time_factor = max(0.8, min(1.0, overs_remaining / (total_overs * 0.25)))
            
            if run_rate >= required_run_rate + 1:
                rate_factor = 1.25
            elif run_rate >= required_run_rate:
                rate_factor = 1.15
            elif run_rate >= required_run_rate - 1:
                rate_factor = 1.05
            else:
                rate_factor = 0.95
            
            final_prob = base_prob * wicket_factor * time_factor * rate_factor
            return max(0.20, min(0.95, final_prob))
    
    def calculate_momentum():
        momentum = 0.0
        par_rr = get_par_score(total_overs) / total_overs
        
        if innings_type == "First Innings":
            momentum += (run_rate - par_rr) / 3
        else:
            momentum += (run_rate - required_run_rate) / 2.5
        
        if wickets_lost <= 2:
            momentum += 0.15
        elif wickets_lost >= 6:
            momentum -= 0.25
        
        if match_phase == "Death Overs" and run_rate > par_rr + 2:
            momentum += 0.15
        elif match_phase == "Powerplay" and run_rate < par_rr - 1:
            momentum -= 0.15
        
        return max(-1, min(1, momentum))
    
    def calculate_pressure():
        pressure = (wickets_lost / 10) ** 1.2 * 0.3
        
        if match_phase == "Death Overs":
            pressure += 0.2
        elif overs_remaining < total_overs * 0.2:
            pressure += 0.15
        
        if innings_type == "Second Innings":
            if required_run_rate > 12:
                pressure += 0.4
            elif required_run_rate > 9:
                pressure += 0.25
            elif runs_needed < 30 and runs_needed > 0:
                pressure += 0.15
        
        return min(1.0, pressure)
    
    win_prob = calculate_win_probability()
    momentum = calculate_momentum()
    pressure = calculate_pressure()
    
    # Display current match state
    st.header("📊 Current Match State")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Score", f"{current_score}/{wickets_lost}", f"{overs_completed} overs")
    
    with col2:
        st.metric("Run Rate", f"{run_rate:.1f}", "per over")
    
    with col3:
        if innings_type == "Second Innings":
            st.metric("Required RR", f"{required_run_rate:.1f}", f"{runs_needed} needed")
        else:
            st.metric("Wickets Left", wickets_remaining, f"{overs_remaining:.1f} overs left")
    
    with col4:
        st.metric("Match Phase", match_phase, f"{batting_team} batting")
    
    st.divider()
    
    # Main analytics
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.header("📈 Win Probability")
        
        # Generate win probability chart data
        overs_data = np.arange(0, total_overs + 1, 1)
        win_prob_data = []
        
        for over in overs_data:
            if over <= overs_completed:
                if innings_type == "First Innings":
                    over_rr = current_score * (over / max(overs_completed, 0.1)) / max(over, 0.1)
                    if over_rr >= 7:
                        prob = 0.65 + (over / total_overs) * 0.1
                    elif over_rr >= 6:
                        prob = 0.55 + (over / total_overs) * 0.05
                    elif over_rr >= 5:
                        prob = 0.45 + (over / total_overs) * 0.03
                    else:
                        prob = 0.35 + (over / total_overs) * 0.02
                else:
                    if over == 0:
                        prob = 0.5
                    else:
                        runs_at_over = current_score * (over / max(overs_completed, 0.1))
                        needed_at_over = target - runs_at_over
                        overs_left_at_over = total_overs - over
                        
                        if overs_left_at_over > 0:
                            rr_at_over = needed_at_over / overs_left_at_over
                            if rr_at_over <= 5:
                                prob = 0.75
                            elif rr_at_over <= 7:
                                prob = 0.60
                            elif rr_at_over <= 9:
                                prob = 0.45
                            elif rr_at_over <= 12:
                                prob = 0.25
                            else:
                                prob = 0.10
                        else:
                            prob = 0.90 if needed_at_over <= 0 else 0.10
            else:
                prob = win_prob * (0.98 + np.random.normal(0, 0.01))
            
            win_prob_data.append(max(0.1, min(0.9, prob)))
        
        # Create chart
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=overs_data[:int(overs_completed)+1],
            y=win_prob_data[:int(overs_completed)+1],
            mode='lines+markers',
            name='Actual',
            line=dict(color='#1f77b4', width=3)
        ))
        
        if overs_completed < total_overs:
            fig.add_trace(go.Scatter(
                x=overs_data[int(overs_completed):],
                y=win_prob_data[int(overs_completed):],
                mode='lines',
                name='Projection',
                line=dict(color='#ff7f0e', width=2, dash='dash')
            ))
        
        fig.update_layout(
            title=f'{batting_team} Win Probability',
            xaxis_title='Overs',
            yaxis_title='Win Probability',
            yaxis=dict(range=[0, 1], tickformat='.0%'),
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.header("🎯 Key Metrics")
        
        st.metric("Win Probability", f"{win_prob:.1%}", 
                 delta=f"{batting_team} favored" if win_prob > 0.5 else f"{bowling_team} favored")
        
        momentum_color = "🟢" if momentum > 0.2 else "🔴" if momentum < -0.2 else "🟡"
        st.metric("Momentum", f"{momentum_color} {momentum:.2f}", 
                 "Positive" if momentum > 0 else "Negative")
        
        pressure_level = "High" if pressure > 0.7 else "Medium" if pressure > 0.4 else "Low"
        st.metric("Pressure Index", f"{pressure:.1%}", pressure_level)
        
        if overs_remaining > 0:
            projected_runs = run_rate * overs_remaining * 0.85
            st.metric("Projected Total", f"{int(current_score + projected_runs)}", 
                     f"+{int(projected_runs)} runs")
    
    st.divider()
    
    # Additional insights
    col1, col2 = st.columns(2)
    
    with col1:
        st.header("📊 Match Insights")
        
        insights = []
        par_rr = get_par_score(total_overs) / total_overs
        
        if innings_type == "First Innings":
            if run_rate > par_rr + 1:
                insights.append("🔥 Excellent scoring rate - building a strong total")
            elif run_rate < par_rr - 1:
                insights.append("⚠️ Below par scoring - need to accelerate")
            
            if wickets_lost <= 2 and overs_completed > total_overs * 0.3:
                insights.append("💪 Solid foundation - wickets in hand for final push")
            elif wickets_lost >= 6:
                insights.append("🚨 Batting collapse risk - need partnerships")
        else:
            if required_run_rate <= 6:
                insights.append("✅ Manageable chase - stay calm and build partnerships")
            elif required_run_rate > 10:
                insights.append("🎯 High-pressure chase - need boundaries every over")
            
            if runs_needed <= 30 and wickets_remaining >= 5:
                insights.append("🏁 Close to victory - don't lose wickets")
        
        if match_phase == "Death Overs":
            insights.append("⚡ Death overs - expect fireworks!")
        
        for insight in insights:
            st.write(insight)
    
    with col2:
        st.header("🎲 Scenario Analysis")
        
        scenarios = {"Conservative": 0.8, "Realistic": 1.0, "Aggressive": 1.2}
        
        st.write("**Projected Totals:**")
        for scenario, factor in scenarios.items():
            if innings_type == "First Innings":
                projected = current_score + (overs_remaining * run_rate * 0.85 * factor)
                st.write(f"{scenario}: {int(projected)} runs")
            else:
                win_chance = min(0.95, win_prob * factor)
                st.write(f"{scenario}: {win_chance:.1%} win chance")

else:
    # Welcome screen
    st.header("🏏 Welcome to CricketSense")
    st.write("Enter match details in the sidebar and click 'Run Analysis' to get started!")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        ### 📈 Win Probability
        - Real-time probability calculation
        - Dynamic format adjustment
        - Professional algorithms
        """)
    
    with col2:
        st.markdown("""
        ### ⚡ Momentum Tracking
        - Dynamic momentum shifts
        - Pressure index calculation
        - Phase-wise analysis
        """)
    
    with col3:
        st.markdown("""
        ### 🎯 Strategic Insights
        - Match situation analysis
        - Scenario projections
        - AI-powered recommendations
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; padding: 1rem;">
    <p>🏏 <strong>#269-The Last Stand</strong> - Professional Cricket Analytics</p>
    <p>"Courage to make the last stand" - Built for cricket's defining moments</p>
</div>
""", unsafe_allow_html=True)