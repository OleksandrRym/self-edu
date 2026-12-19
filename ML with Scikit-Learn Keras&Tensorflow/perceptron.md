# MATH

# Perceptron
![](img/perceptron/perceptron.png)


![](ML with Scikit-Learn Keras&Tensorflow/img/perceptron/perceptron_iris_cheatsheet.png)
## x1, x2 (inputs) 
  - данні про 1 приклад
  - 1,2 це номер ознаки дослідження (for example висота та ширина)
    
## x W1, x W2 (Weight)
  - на скільки нам важливі данні
  - на скільки їх множимо

## b (Bias)
  - Зсув що додається до суми окремо від ознак 

## Σ (Sigma)
- операція додати все

## Wi Xi 
- Добуток ваги на ознаку

## η (ETA / learning rate)
- На скільки сильно можна зсунути ваги після помилки
- при великому значенні можна перепригнути ідеальні ваги

## Σ Wi Xi +b
- W1 X1 + W2 X2 + B

## Z (net input)
- число яке прийшло з попереднього обчислення 

## Z >= 0 ? (threshold / step function)
- Функція яка перетворює число net input в відповідь для моделі ( склав/не склав)

## ŷ (Y-hat)
- model answer

# Code 
## Fit 
- підігнати модель під данні
```python
import numpy as np

class Perceptron:
    def __init__(self, eta = 0.01, n_iter=50, random_state=1 ):
        self.eta = eta
        self.n_iter = n_iter
        self.random_state = random_state

    def fit(self, X, y):
        rgen = np.random.RandomState(self.random_state)
        self.w_ = rgen.normal(loc=0.0, scale=0.01, size=X.shape[1])
        self.b_ = np.float64(0.)
        self.errors_ = []

        for i in range(self.n_iter):
            errors = 0
            for xi, target in zip(X, y):
                update = self.eta * (target - self.predict(xi))
                self.w_ += update * xi
                self.b_ += update
                errors += int(update != 0.0)
            self.errors_.append(errors)
        return self

    def net_input(self,X):
        return np.dot(X, self.w_) + self.b_

    def predict(self, X):
        return np.where(self.net_input(X) >= 0.0, 1, 0)
```