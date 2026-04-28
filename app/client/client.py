import streamlit as st
import json
import  requests
import pandas as pd
from user_input import user_input_feats


# Endpoint
url = 'http://localhost:8111/get_predict_proba'

def main():
    st.set_page_config(page_title="Online Diabetes Diagnostics", page_icon=':hospital:')
    st.title(':hospital: :blue[Online Diabetes Diagnostic] :hospital:')
    st.write("""
             ## Simple Diabetes Prediction App
             
             #### :orange[This App predict diabetes cases into Pos/Neg]
             
             """)
    st.sidebar.header(":blue[Input Medical Analysis]")
    # Get user input
    new_data = user_input_feats()
    dataframe = pd.DataFrame(new_data, index=[0])
    st.write("### Current Input:")
    st.dataframe(dataframe)
    
    # Send data to API
    user_request = json.dumps(new_data)
    try:
        server_response = requests.post(url, data=user_request, headers={"Content-Type": "application/json"})
        if server_response.status_code == 200:
            result = server_response.json()
            prediction, probability = result['class'], result['probability']
            
            if prediction == 1:
                # st.write(f"### Class: {prediction}")
                st.success(f"## :red[Positive] :cry:")
                
            else:
                st.success(f"## :green[Negative] :smile:")
            st.success(f"### Probability: **{probability * 100:.1f}%**")
        else:
            st.error(f"Server Error: {server_response.status_code}")
            st.text(server_response.text)
            
    except Exception as e:
        st.error("Failed to connect to prediction API")
        st.exception(e)
        
            
if __name__ == "__main__":
    main()