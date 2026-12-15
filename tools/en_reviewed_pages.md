<!-- page 226 -->

### Part A Differentiation and Integration of the Elementary Functions {#chapter-03-s1}

### 3.1 The Simplest Rules for Differentiation and Their Applications {#chapter-03-s2}

Although problems of integration are usually of greater importance than those of differentiation, the latter offer less formal difficulty than the former. Therefore it is a natural procedure first to master the art of differentiating the widest possible classes of functions; then by the fundamental theorem (Section 2.9) the results of differentiation are available for evaluating integrals. In the following sections we shall pursue such applications of the fundamental theorem. To a certain extent we shall make a fresh start and develop techniques of integration systematically on the basis of certain general rules for differentiation.

***a. Rules for Differentiation***

We assume that in the interval under consideration the functions $f(x)$ and $g(x)$ are differentiable; then the following rules are basic.

*Rule 1. Multiplication by a Constant.* For any constant $c$, the function $\phi(x) = cf(x)$ is differentiable, and

<div class="numbered-equation"><span>(1)</span> $\phi'(x) = cf'(x).$</div>

The obvious proof was given in Chapter 2, p. 165.

<!-- page 227 -->

*Rule 2. Derivative of a Sum.* If $\phi(x) = f(x) + g(x)$, then $\phi(x)$ is differentiable and

<div class="numbered-equation"><span>(2)</span> $\phi'(x) = f'(x) + g'(x);$</div>

that is, the operations of differentiation and addition are interchangeable. The same holds for the sum of a finite number $n$ of differentiable functions

$$\phi(x) = \sum_{\nu=1}^{n} f_{\nu}(x),$$

for which we obtain

$$\phi'(x) = \sum_{\nu=1}^{n} f'_{\nu}(x).$$

The proof is obvious from the definition of derivative.

*Rule 3. Derivative of a Product.* If $\phi(x) = f(x)g(x)$, then $\phi(x)$ is differentiable and

<div class="numbered-equation"><span>(3)</span> $\phi'(x) = f(x)g'(x) + g(x)f'(x).$</div>

The proof follows from the equation

[![Expansion of the difference quotient of the product.](../scans/reviewed/227-difference.png)](../scans/reviewed/227-difference.png)

Taking the limit in this expression as $h \to 0$ yields Eq. (3).

This formula becomes more elegant if we divide<sup>1</sup> by $\phi(x) = f(x)g(x)$. We then obtain

$$\frac{\phi'(x)}{\phi(x)} = \frac{f'(x)}{f(x)} + \frac{g'(x)}{g(x)}.$$

Using the notation of differentials (Chapter 2, p. 179) we may also rewrite Eq. (3) as

$$d(fg) = f\,dg + g\,df.$$

By induction we obtain for the derivative of a product of $n$ factors an expression consisting of $n$ terms, each of which consists of the derivative of one factor multiplied by all the other factors of the

<small><sup>1</sup> We must, of course, assume that $\phi(x)$ is nowhere equal to zero.</small>

<!-- page 228 -->

original product:

[![Expansion of the derivative of a product of n factors.](../scans/reviewed/228-product.png)](../scans/reviewed/228-product.png)

or on division by $\phi(x) = f_1(x) f_2(x) \cdots f_n(x)$

[![The derivative divided by the original product.](../scans/reviewed/228-sum.png)](../scans/reviewed/228-sum.png)

which is valid where $\phi(x) \ne 0$.

By repeated application of the rule for the derivative of a product we can obtain *formulas for the second and higher derivatives* as well. We have for the second derivative

[![The second derivative of a product, in three steps.](../scans/reviewed/228-second.png)](../scans/reviewed/228-second.png)

*Leibnitz’s Rule.* The reader should prove by induction that the $n$th derivative of a product may be found according to the following rule (Leibnitz’s rule):

[![Leibnitz’s rule for the nth derivative of a product.](../scans/reviewed/228-leibnitz.png)](../scans/reviewed/228-leibnitz.png)

Here $\binom{n}{1} = n$, $\binom{n}{2} = [n(n-1)]/2!$, etc., denote the binomial coefficients.

*Rule 4. Derivative of a Quotient.* For a quotient

$$\phi(x) = \frac{f(x)}{g(x)}$$

<!-- page 229 -->

the following rule holds: The function $\phi(x)$ is differentiable at every point at which $g(x)$ does not vanish, and

<div class="numbered-equation"><span>(4)</span> $\displaystyle\phi'(x) = \frac{g(x)f'(x)-g'(x)f(x)}{[g(x)]^2}.$</div>

If $\phi(x) \ne 0$, this can be written as

$$\frac{\phi'(x)}{\phi(x)} = \frac{f'(x)}{f(x)} - \frac{g'(x)}{g(x)}.$$

**Proof.** If we assume the differentiability of $\phi(x)$, we can apply the product rule to $f(x) = \phi(x)g(x)$ and conclude

$$f'(x) = \phi(x)g'(x) + g(x)\phi'(x).$$

By substituting $f(x)/g(x)$ for $\phi(x)$ on the right and solving for $\phi'(x)$, we obtain Rule 4.

We can prove the differentiability of $\phi(x)$ as well as the rule if we write

[![Expansion of the difference quotient for the quotient rule.](../scans/reviewed/229-difference.png)](../scans/reviewed/229-difference.png)

If we now let $h$ tend to zero we arrive at the result stated; for by hypothesis the denominator does not tend to zero but to the limit $[g(x)]^2$, and the two terms of the numerator have limits $g(x)f'(x)$ and $g'(x)f(x)$, respectively. This proves both the existence of the limit on the left side and the differentiation formula.

***b. Differentiation of the Rational Functions***

First, we derive once more the formula

$$\frac{d}{dx} x^n = nx^{n-1}$$

for every positive integer $n$, invoking the rule for differentiating a product. We think of $x^n$ as a product of $n$ factors, $x^n = x \cdots x$, and thus obtain

[![Power rule derived by differentiating n factors.](../scans/reviewed/229-power.png)](../scans/reviewed/229-power.png)

<!-- page 230 -->

The second derivative of the function $x^n$ follows from this formula and eq. (1)

$$\frac{d^2}{dx^2}x^n = n(n-1)x^{n-2}.$$

Continuing, we obtain the higher derivatives

[![The third through nth derivatives of x to the power n.](../scans/reviewed/230-higher.png)](../scans/reviewed/230-higher.png)

From the last of these formulas it is clear that the $n$th derivative of $x^n$ is a constant, whereas the $(n + 1)$th derivative vanishes everywhere.

By using our first two rules and the rule for differentiating powers we can differentiate any polynomial $y = a_0 + a_1x + a_2x^2 + \cdots + a_n x^n$, obtaining

$$y' = a_1 + 2a_2x + 3a_3x^2 + \cdots + na_nx^{n-1};$$

furthermore,

[![The second derivative of the polynomial.](../scans/reviewed/230-polynomial.png)](../scans/reviewed/230-polynomial.png)

and so on.

The derivative of any rational function can now be found with the help of the quotient rule. In particular, we again deduce the differentiation formula for the function $x^n$, where $n = -m$ is a negative integer. Application of the quotient rule, together with the fact that the derivative of a constant is equal to zero, gives the result

$$(d/dx)(1/x^m) = -mx^{m-1}/x^{2m} = -m/x^{m+1},$$

or, if we take $m = -n$,

$$\frac{d}{dx} x^n = nx^{n-1},$$

which agrees formally with the result for positive values of $n$ and with the results given earlier (p. 164).

***c. Differentiation of the Trigonometric Functions***

For the trigonometric functions $\sin x$ and $\cos x$ we have already obtained (p. 165) the differentiation formulas

$$\frac{d}{dx}\sin x = \cos x \quad\text{and}\quad \frac{d}{dx}\cos x = -\sin x.$$

<!-- page 231 -->

The quotient rule now enables us to differentiate the functions

$$y = \tan x = \frac{\sin x}{\cos x} \quad\text{and}\quad y = \cot x = \frac{\cos x}{\sin x}.$$

According to the rule, the derivative of the first of these functions is

$$y' = \frac{\cos^2 x + \sin^2 x}{\cos^2 x} = \frac{1}{\cos^2 x},$$

so that

$$\frac{d}{dx}\tan x = \frac{1}{\cos^2 x} = \sec^2 x = 1 + \tan^2 x.$$

Similarly, we obtain

$$\frac{d}{dx}\cot x = -\frac{1}{\sin^2 x} = -\operatorname{cosec}^2 x = -(1 + \cot^2 x).$$

To the differentiation formulas for $\sin x$, $\cos x$, $\tan x$, and $\cot x$ correspond the following integration formulas:

<div class="equation-pair">$\displaystyle\int \cos x\,dx = \sin x,$ $\displaystyle\int \sin x\,dx = -\cos x,$</div>
<div class="equation-pair">$\displaystyle\int \frac{1}{\cos^2 x}\,dx = \tan x,$ $\displaystyle\int \frac{1}{\sin^2 x}\,dx = -\cot x.$</div>

From these formulas we obtain by way of the fundamental rule of Section 2.9, p. 190 the value of the definite integral between any limits, the only restriction being that when the last two formulas are used, the interval of integration must not contain any point of discontinuity of the integrand such as an odd multiple of $\pi/2$ in the first case, and an even multiple of $\pi/2$ in the second. For example,

$$\int_a^b \cos x\,dx = \left.\sin x\right|_a^b = \sin b - \sin a.$$

### 3.2 The Derivative of the Inverse Function {#chapter-03-s3}

***a. General Formula***

We have seen on p. 45 that a continuous function $y = f(x)$ has a continuous inverse in every interval in which it is monotonic. Precisely:

*If $a \le x \le b$ is an interval in which the continuous function $y = f(x)$ is monotonic, and if $f(a) = \alpha$ and $f(b) = \beta$, then $f$ has an inverse function which in the interval between $\alpha$ and $\beta$ is continuous and monotonic.*

As pointed out on p. 177, the sign of the derivative provides a simple test for seeing when a function is monotonic and therefore has an inverse. A differentiable function is continuous, and is monotonic

<!-- page 232 -->

increasing in an interval where $f'(x)$ is greater than zero, and monotonic decreasing in an interval for which $f'(x)$ is everywhere less than zero.

We shall now characterize the derivative of the inverse function by proving the following theorem.

**Theorem.** *If the function $y = f(x)$ is differentiable in the interval $a < x < b$, and either $f'(x) > 0$ or $f'(x) < 0$ throughout the interval, then the inverse function $x = \phi(y)$ also possesses a derivative at every interior point of its interval of definition: the derivatives of $y = f(x)$ and of its inverse $x = \phi(y)$ satisfy the relation $f'(x) \cdot \phi'(y) = 1$ at corresponding values $x$, $y$.*

This relation can also be put in the form

<div class="numbered-equation"><span>(5)</span> $\displaystyle\frac{dy}{dx} = \frac{1}{\dfrac{dx}{dy}}.$</div>

This last formula again illustrates the suitability of Leibnitz’s notation: the symbolic quotient $dy/dx$ can be treated in formulas as if it were an actual fraction.

**Proof.** The proof of the theorem is simple. Writing the derivative as the limit of a difference quotient, we have

$$y' = f'(x) = \lim_{\Delta x \to 0} \frac{\Delta y}{\Delta x} = \lim_{x_1 \to x} \frac{y_1 - y}{x_1 - x},$$

where $x$ and $y = f(x)$, and $x_1$ and $y_1 = f(x_1)$, respectively denote pairs of corresponding values. By hypothesis the first of these limiting values is not equal to zero. Because of the continuity of $y = f(x)$ and $x = \phi(y)$, the relations $y_1 \to y$ and $x_1 \to x$ are equivalent. Therefore the limiting value

$$\lim_{x_1 \to x}\frac{x_1-x}{y_1-y} = \lim_{y_1 \to y}\frac{x_1-x}{y_1-y}$$

exists and is equal to $1/f'(x)$. On the other hand, the limiting value on the right-hand side is by definition the derivative $\phi'(y)$ of the inverse function $\phi(y)$, and our formula is proved.

The simple geometrical meaning of the formula is clearly shown in Fig. 3.1. The tangent to the curve $y = f(x)$ or $x = \phi(y)$ makes an angle $\alpha$ with the positive $x$-axis, and an angle $\beta$ with the positive $y$-axis; from the geometrical interpretation of the derivative of a function as the slope of the tangent

$$f'(x) = \tan \alpha, \qquad \phi'(y) = \tan \beta.$$

Since the sum of the angles $\alpha$ and $\beta$ is $\pi/2$, $\tan \alpha \tan \beta = 1$, and this relationship is exactly equivalent to our differentiation formula.

<!-- page 234 -->

[![Parabola with the axes and the equation of the curve.](../scans/reviewed/234-parabola.png)](../scans/reviewed/234-parabola.png)

**Figure 3.2** Parabola.

[![Cubical parabola with the axes and the equation of the curve.](../scans/reviewed/234-cubical.png)](../scans/reviewed/234-cubical.png)

**Figure 3.3** Cubical parabola.

<!-- page 260 -->

[![Hyperbola with its asymptote, axes and shaded sector.](../scans/reviewed/260-sector.png)](../scans/reviewed/260-sector.png)

**Figure 3.12**

[![Hyperbolic functions illustrated on the unit hyperbola.](../scans/reviewed/260-functions.png)](../scans/reviewed/260-functions.png)

**Figure 3.13** To illustrate the hyperbolic functions.

<!-- page 288 -->

### Table of Elementary Integrals {#chapter-03-s13}

<table class="integral-table">
<thead><tr><td></td><th scope="col">$F'(x) = f(x)$</th><th scope="col">$\displaystyle F(x) = \int f(x)\,dx$</th></tr></thead>
<tbody>
<tr><th scope="row">1.</th><td>$\displaystyle x^a \quad(a\ne-1)$</td><td>$\displaystyle \frac{x^{a+1}}{a+1}$</td></tr>
<tr><th scope="row">2.</th><td>$\displaystyle \frac1x$</td><td>$\displaystyle \log |x|$</td></tr>
<tr><th scope="row">3.</th><td>$\displaystyle e^x$</td><td>$\displaystyle e^x$</td></tr>
<tr><th scope="row">4.</th><td>$\displaystyle a^x \quad(a\ne1)$</td><td>$\displaystyle \frac{a^x}{\log a}$</td></tr>
<tr><th scope="row">5.</th><td>$\displaystyle \sin x$</td><td>$\displaystyle -\cos x$</td></tr>
<tr><th scope="row">6.</th><td>$\displaystyle \cos x$</td><td>$\displaystyle \sin x$</td></tr>
<tr><th scope="row">7.</th><td>$\displaystyle \frac{1}{\sin^2 x}$ $\displaystyle (= \operatorname{cosec}^2 x)$</td><td>$\displaystyle -\cot x$</td></tr>
<tr><th scope="row">8.</th><td>$\displaystyle \frac{1}{\cos^2 x}$ $\displaystyle (= \sec^2 x)$</td><td>$\displaystyle \tan x$</td></tr>
<tr><th scope="row">9.</th><td>$\displaystyle \sinh x$</td><td>$\displaystyle \cosh x$</td></tr>
<tr><th scope="row">10.</th><td>$\displaystyle \cosh x$</td><td>$\displaystyle \sinh x$</td></tr>
<tr><th scope="row">11.</th><td>$\displaystyle \frac{1}{\sinh^2 x}$ $\displaystyle (= \operatorname{cosech}^2 x)$</td><td>$\displaystyle -\coth x$</td></tr>
<tr><th scope="row">12.</th><td>$\displaystyle \frac{1}{\cosh^2 x}$ $\displaystyle (= \operatorname{sech}^2 x)$</td><td>$\displaystyle \tanh x$</td></tr>
<tr><th scope="row">13.</th><td>$\displaystyle \frac{1}{\sqrt{1-x^2}} \quad (\lvert x\rvert < 1)$</td><td>$\displaystyle \begin{cases}\text{arc sin}\,x\\-\text{arc cos}\,x\end{cases}$</td></tr>
<tr><th scope="row">14.</th><td>$\displaystyle \frac{1}{1+x^2}$</td><td>$\displaystyle \begin{cases}\text{arc tan}\,x\\-\text{arc cot}\,x\end{cases}$</td></tr>
<tr><th scope="row">15.</th><td>$\displaystyle \frac{1}{\sqrt{1+x^2}}$</td><td>$\displaystyle \text{ar sinh}\,x$ $\displaystyle = \log(x+\sqrt{1+x^2})$</td></tr>
<tr><th scope="row">16.</th><td>$\displaystyle \frac{1}{\pm\sqrt{x^2-1}} \quad (\lvert x\rvert > 1)$</td><td>$\displaystyle \text{ar cosh}\,x$ $\displaystyle = \log(x\pm\sqrt{x^2-1})$</td></tr>
<tr><th scope="row">17.</th><td>$\displaystyle \frac{1}{1-x^2} \quad(\lvert x\rvert < 1)$</td><td>$\displaystyle \text{ar tanh}\,x$ $\displaystyle = \frac12\log\frac{1+x}{1-x}$</td></tr>
<tr><th scope="row">17.</th><td>$\displaystyle \frac{1}{1-x^2} \quad(\lvert x\rvert > 1)$</td><td>$\displaystyle \text{ar coth}\,x$ $\displaystyle = \frac12\log\frac{x+1}{x-1}$</td></tr>
</tbody>
</table>

<!-- page 603 -->

[![Superposition of two sinusoidal vibrations, with both components and their sum.](../scans/reviewed/603-vibrations.png)](../scans/reviewed/603-vibrations.png)

**Figure 8.3** Combination of vibrations. (Proportions of the figure correspond to the assumption $\omega = 1$.)

<!-- page 604 -->

[![Four partial sums of sines, labeled I through IV.](../scans/reviewed/604-vibrations.png)](../scans/reviewed/604-vibrations.png)

**Figure 8.4** Combination of vibrations.

I: $\sin x$ $-\,(\sin 2x)/2$;

II: $\sin x$ $-\,(\sin 2x)/2$ $+\,(\sin 3x)/3$;

III: $\sin x$ $-\,(\sin 2x)/2$ $+\,(\sin 3x)/3$ $-\,(\sin 4x)/4$;

IV: $\sin x$ $-\,(\sin 2x)/2$ $+\,(\sin 3x)/3$ $-\,(\sin 4x)/4$ $+\,(\sin 5x)/5$ $-\,(\sin 6x)/6$ $+\,(\sin 7x)/7$.

<!-- page 605 -->

[![Curves for the four trigonometric polynomials.](../scans/reviewed/605-vibrations.png)](../scans/reviewed/605-vibrations.png)

**Figure 8.5** Combination of vibrations. The curves correspond to the trigonometrical polynomials obtained by taking 3, 5, 6, and 8 terms respectively of the series

<div class="equation-terms">$\displaystyle\frac{\sin x}{1}$ $\displaystyle +\,2\frac{\sin 2x}{2}$ $\displaystyle +\,\frac{\sin 3x}{3}$ $\displaystyle +\,\frac{\sin 5x}{5}$ $\displaystyle +\,2\frac{\sin 6x}{6}$ $\displaystyle +\,\frac{\sin 7x}{7}$ $\displaystyle +\,\frac{\sin 9x}{9}$ $\displaystyle +\,2\frac{\sin 10x}{10}$ $+\,\cdots.$</div>
