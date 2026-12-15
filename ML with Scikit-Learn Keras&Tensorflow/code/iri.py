import os
import pandas as pd

if __name__ == '__main__':
    s = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
    df = pd.read_csv(s,header=None, encoding='utf-8')
    df.tail()
    print(df.tail())
