from functions.plot import plot_history
from functions.data import download_data
import plotly.graph_objects as go
plot_history('BTC-USD')

df = download_data('BTC-USD')

df['MA9'] = df['Close'].rolling (9).mean()
df['MA72'] = df['Close'].rolling(72).mean()

fig= go.Figure() 
df