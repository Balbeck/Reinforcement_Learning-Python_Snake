## Q_Table
Elle stocke:
` Q(state, action) = qualite attendue `
Donc il faut un state discret et un nombre fini d'actions
 - Le State est genere sous forme de Tuple par l'interpreter
 - Le nombre d'actions possibles sont ["LEFT", "STRAIGHT", "RIGHT"]

Donc dans un Q_Table chaque ligne represente un score pour chaque action
`Q[state] = [Q_left, Q_straight, Q_right]`
i.e:
`Q[state] = [1.2, 03, -4.2]`

