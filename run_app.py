import sys
from streamlit.web import cli as stcli

if__name__=='__main__':
   sys.argv = ["streamlit", "run_app.py"]    
   sys.exit(stcli.main())