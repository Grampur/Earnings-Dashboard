import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import time
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from ibapi.client import EClient # pyright: ignore[reportMissingImports]
from ibapi.wrapper import EWrapper # pyright: ignore[reportMissingImports]
from ibapi.contract import Contract # pyright: ignore[reportMissingImports]
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

class IBApp (EWrapper, EClient):
    
    def __init__(self):
        EClient.__init__(self, self)
        self.connected = False
        self.historical_data = {}

    def error(self, reqId, errorCode, errorString, *args):
        if errorCode == 2176 and "fractional share" == errorString.lower():
            return
        print(f"ReqId: {reqId} | Error: {errorCode} | msg: {errorString}")
        if args:
            print(f"Additional error information {args}")

    def nextValidId(self, orderId):
        self.connected = True
        print("Connected to IB")

    def historicalData(self, reqId, bar):
        if reqId not in self.historical_data:
            self.historical_data[reqId] = []
        
        self.historical_data[reqId].append({
            'date' : bar.date,
            'open' : bar.open,
            'high' : bar.high,
            'low' : bar.low,
            "close" : bar.close,
            'volume' : bar.volume
        })
    
    def historicalDataEnd(self, reqId, start, end):
        print(f"Historical data received for redId : {reqId}")
    

        