import streamlit as st


def main():
    st.set_page_config(page_title="Walk/Run Calculator", layout="centered")
    
    # Custom CSS to keep sub-columns side by side on mobile
    st.markdown("""
    <style>
    @media (max-width: 768px) {
        /* Target nested columns (subcolumns) to stay side by side */
        div[data-testid="stColumn"] div[data-testid="stColumn"] {
            flex: 1 !important;
            min-width: auto !important;
            width: auto !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.title("Walk/Run Calculator")
    st.markdown("Calculate total distance and time for your interval workout")

    # Walk Segment
    st.subheader("Walk Segment")
    walk_mode = st.radio(
        "Walk input:",
        ["Time", "Distance"],
        horizontal=True,
        label_visibility="collapsed",
        key="walk_mode"
    )
    walk_by_distance = walk_mode == "Distance"

    w_col1, w_col2 = st.columns(2)
    with w_col1:
        if walk_by_distance:
            st.write("Distance")
            w_d_subcol1, w_d_subcol2 = st.columns(2)
            with w_d_subcol1:
                st.caption("km")
                walk_dist_km = st.number_input("km", min_value=0, value=0, step=1, key="walk_dist_km", label_visibility="collapsed")
            with w_d_subcol2:
                st.caption("m")
                walk_dist_m = st.number_input("m", min_value=0, max_value=999, value=500, step=100, key="walk_dist_m", label_visibility="collapsed")
            walk_distance = walk_dist_km + walk_dist_m / 1000
        else:
            st.write("Time")
            w_t_subcol1, w_t_subcol2 = st.columns(2)
            with w_t_subcol1:
                st.caption("min")
                walk_time_min = st.number_input("min", min_value=0, value=5, step=1, key="walk_time_min", label_visibility="collapsed")
            with w_t_subcol2:
                st.caption("sec")
                walk_time_sec = st.number_input("sec", min_value=0, max_value=59, value=0, step=5, key="walk_time_sec", label_visibility="collapsed")
            walk_time = walk_time_min + walk_time_sec / 60

    with w_col2:
        st.write("Pace (min/km)")
        w_p_subcol1, w_p_subcol2 = st.columns(2)
        with w_p_subcol1:
            st.caption("min")
            walk_pace_min = st.number_input("min", min_value=0, value=10, step=1, key="walk_pace_min", label_visibility="collapsed")
        with w_p_subcol2:
            st.caption("sec")
            walk_pace_sec = st.number_input("sec", min_value=0, max_value=59, value=0, step=5, key="walk_pace_sec", label_visibility="collapsed")

    st.divider()

    # Run Segment
    st.subheader("Run Segment")
    run_mode = st.radio(
        "Run input:",
        ["Time", "Distance"],
        horizontal=True,
        label_visibility="collapsed",
        key="run_mode"
    )
    run_by_distance = run_mode == "Distance"

    r_col1, r_col2 = st.columns(2)
    with r_col1:
        if run_by_distance:
            st.write("Distance")
            r_d_subcol1, r_d_subcol2 = st.columns(2)
            with r_d_subcol1:
                st.caption("km")
                run_dist_km = st.number_input("km", min_value=0, value=1, step=1, key="run_dist_km", label_visibility="collapsed")
            with r_d_subcol2:
                st.caption("m")
                run_dist_m = st.number_input("m", min_value=0, max_value=999, value=0, step=100, key="run_dist_m", label_visibility="collapsed")
            run_distance = run_dist_km + run_dist_m / 1000
        else:
            st.write("Time")
            r_t_subcol1, r_t_subcol2 = st.columns(2)
            with r_t_subcol1:
                st.caption("min")
                run_time_min = st.number_input("min", min_value=0, value=5, step=1, key="run_time_min", label_visibility="collapsed")
            with r_t_subcol2:
                st.caption("sec")
                run_time_sec = st.number_input("sec", min_value=0, max_value=59, value=0, step=5, key="run_time_sec", label_visibility="collapsed")
            run_time = run_time_min + run_time_sec / 60

    with r_col2:
        st.write("Pace (min/km)")
        r_p_subcol1, r_p_subcol2 = st.columns(2)
        with r_p_subcol1:
            st.caption("min")
            run_pace_min = st.number_input("min", min_value=0, value=6, step=1, key="run_pace_min", label_visibility="collapsed")
        with r_p_subcol2:
            st.caption("sec")
            run_pace_sec = st.number_input("sec", min_value=0, max_value=59, value=0, step=5, key="run_pace_sec", label_visibility="collapsed")

    st.divider()

    rounds = st.number_input(
        "Number of rounds (1 walk + 1 run)", min_value=1, value=3, step=1
    )

    st.divider()

    # Convert pace from min:sec to decimal
    walk_pace = walk_pace_min + walk_pace_sec / 60
    run_pace = run_pace_min + run_pace_sec / 60

    # Calculate walk segment
    if walk_by_distance:
        walk_time = walk_distance * walk_pace
    else:
        walk_distance = walk_time / walk_pace

    # Calculate run segment
    if run_by_distance:
        run_time = run_distance * run_pace
    else:
        run_distance = run_time / run_pace

    total_distance = (walk_distance + run_distance) * rounds
    total_time_min = (walk_time + run_time) * rounds

    # Format total time
    hours = int(total_time_min // 60)
    minutes = int(total_time_min % 60)
    seconds = int((total_time_min - int(total_time_min)) * 60)

    if hours > 0:
        time_str = f"{hours}h {minutes}m {seconds}s"
    else:
        time_str = f"{minutes}m {seconds}s"

    # Format pace for display
    walk_pace_str = f"{walk_pace_min}:{walk_pace_sec:02d}"
    run_pace_str = f"{run_pace_min}:{run_pace_sec:02d}"

    # Format distances for breakdown
    def format_distance(km):
        if km < 1:
            return f"{int(km * 1000)}m"
        else:
            return f"{km:.2f} km"

    # Format times for breakdown
    def format_time(t_min):
        if t_min < 1:
            return f"{int(t_min * 60)}s"
        else:
            t_whole = int(t_min)
            t_sec = int((t_min - t_whole) * 60)
            if t_sec > 0:
                return f"{t_whole}m {t_sec}s"
            else:
                return f"{t_whole} min"

    # Results
    st.subheader("Results")

    res_col1, res_col2 = st.columns(2)
    with res_col1:
        st.metric("Total Distance", f"{total_distance:.2f} km")
    with res_col2:
        st.metric("Total Time", time_str)

    # Breakdown - show entered metric as primary
    with st.expander("See breakdown"):
        st.write(f"**Per round:**")

        # Walk breakdown
        if walk_by_distance:
            walk_input_str = format_distance(walk_distance)
            walk_calc_str = format_time(walk_time)
            st.write(f"- Walk: {walk_input_str} @ {walk_pace_str} min/km = {walk_calc_str}")
        else:
            walk_input_str = format_time(walk_time)
            walk_calc_str = format_distance(walk_distance)
            st.write(f"- Walk: {walk_input_str} @ {walk_pace_str} min/km = {walk_calc_str}")

        # Run breakdown
        if run_by_distance:
            run_input_str = format_distance(run_distance)
            run_calc_str = format_time(run_time)
            st.write(f"- Run: {run_input_str} @ {run_pace_str} min/km = {run_calc_str}")
        else:
            run_input_str = format_time(run_time)
            run_calc_str = format_distance(run_distance)
            st.write(f"- Run: {run_input_str} @ {run_pace_str} min/km = {run_calc_str}")

        st.write(f"- Round total: {format_distance(walk_distance + run_distance)}, {format_time(walk_time + run_time)}")


if __name__ == "__main__":
    main()
