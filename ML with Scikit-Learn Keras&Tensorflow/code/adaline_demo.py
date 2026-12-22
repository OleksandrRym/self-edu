from adaline import AdalineGD
import numpy as np
import pandas as pd

def trainAdaline(X,y):
    adaline = AdalineGD(eta=0.01, n_iter=7)
    adaline.fit(X, y)
    print(adaline.losses_)
    print(adaline.w_)

if __name__ == '__main__':
    s = 'https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data'
    df = pd.read_csv(s, header=None, encoding='utf-8')
    print(df)
    y = df.iloc[0:100, 4].values
    y = np.where(y == 'Iris-setosa', 0, 1)  # if Iris-setosa = 0; else 1
    X = df.iloc[0:100, [0, 2]].values  # take only 2 features
    trainAdaline(X, y)
