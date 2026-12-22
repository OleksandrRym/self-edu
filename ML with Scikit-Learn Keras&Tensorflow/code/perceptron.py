import numpy as np

class Perceptron:
    def __init__(self, eta = 0.01, n_iter=50, random_state=1):
        self.eta = eta
        self.n_iter = n_iter
        self.random_state = random_state

    def fit(self, X, y):
        rgen = np.random.RandomState(self.random_state)
        self.w_ = rgen.normal(loc=0.0, scale=0.01, size=X.shape[1])
        self.b_ = np.float64(0.)
        self.errors_ = []

        for _ in range(self.n_iter): # epoch loop
            errors = 0
            for xi, target in zip(X, y):                        # xi= features([5.1, 1.4]) ; target 0 or 1
                update = self.eta * (target - self.predict(xi)) # update = 0.01 * (1-0) = 0.01
                self.w_ += update * xi                          #w_ = 0.01* ([5,1][1,4])
                self.b_ += update                               #b_ = 0.01
                errors += int(update != 0.0)
            self.errors_.append(errors)
        return self

    def net_input(self,X):
        return np.dot(X, self.w_) + self.b_ #Σ WiXi + b

    def predict(self, X):
        return np.where(self.net_input(X) >= 0.0, 1, 0)   #if net_input > 0 ? 1 : 0