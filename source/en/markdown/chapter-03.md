# Chapter 3. The Techniques of Calculus

<a id="page-226"></a>

## Page 201

[Original page](../../scans/p0226.png)

### Part A Differentiation and Integration of the Elementary Functions {#chapter-03-s1}

### 3.1 The Simplest Rules for Differentiation and Their Applications {#chapter-03-s2}

Although problems of integration are usually of greater importance than those of differentiation, the latter offer less formal difficulty than the former. Therefore it is a natural procedure first to master the art of differentiating the widest possible classes of functions; then by the fundamental theorem (Section 2.9) the results of differentiation are available for evaluating integrals. In the following sections we shall pursue such applications of the fundamental theorem. To a certain extent we shall make a fresh start and develop techniques of integration systematically on the basis of certain general rules for differentiation.

***a. Rules for Differentiation***

We assume that in the interval under consideration the functions $f(x)$ and $g(x)$ are differentiable; then the following rules are basic.

*Rule 1. Multiplication by a Constant.* For any constant $c$, the function $\phi(x) = cf(x)$ is differentiable, and

<div class="numbered-equation"><span>(1)</span> $\phi'(x) = cf'(x).$</div>

The obvious proof was given in Chapter 2, p. 165.

<a id="page-227"></a>

## Page 202

[Original page](../../scans/p0227.png)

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

<a id="page-228"></a>

## Page 203

[Original page](../../scans/p0228.png)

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

<a id="page-229"></a>

## Page 204

[Original page](../../scans/p0229.png)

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

<a id="page-230"></a>

## Page 205

[Original page](../../scans/p0230.png)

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

<a id="page-231"></a>

## Page 206

[Original page](../../scans/p0231.png)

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

<a id="page-232"></a>

## Page 207

[Original page](../../scans/p0232.png)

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

<a id="page-233"></a>

## Page 208

[Original page](../../scans/p0233.png)

[![Figure 3.1](../scans/reflow-figures/0233-001-01.png)](../scans/reflow-figures/0233-001-01.png)

**Figure 3.1** Differentiation of the inverse function.

*Critical Points*

We have hitherto expressly assumed that either $f'(x)>0$ or $f'(x)<0$, that is, that $f'(x)$ is never zero. What, then, happens if $f'(x)=0$? If $f'(x)=0$ everywhere in an interval, then $f$ is constant there, and consequently has no inverse because the same value of $y$ corresponds to all values of $x$ in the interval. If $f'(x)=0$ only at isolated “critical” points (and if $f'(x)$ is assumed continuous), then we have two cases, according to whether on passing through these points $f'(x)$ changes sign, or not. In the first case this point separates a point where the function is monotonic increasing from another where it is monotonic decreasing. In the neighborhood of such a point there can be no single-valued inverse function. In the second case the vanishing of the derivative does not contradict the monotonic character of the function $y=f(x)$, so that a single-valued inverse exists. However, the inverse function is no longer differentiable at the corresponding point; in fact, its derivative is infinite there. The functions $y=x^2$ and $y=x^3$ at the point $x=0$ offer examples of the two types. Figure 3.2 and Fig. 3.3 illustrate the behavior of the two functions upon passing through the origin and at the same time show that the function $y=x^3$ has a single-valued inverse, whereas the other function $y=x^2$ does not.

<a id="page-234"></a>

## Page 209

[Original page](../../scans/p0234.png)

[![Parabola with the axes and the equation of the curve.](../scans/reviewed/234-parabola.png)](../scans/reviewed/234-parabola.png)

**Figure 3.2** Parabola.

[![Cubical parabola with the axes and the equation of the curve.](../scans/reviewed/234-cubical.png)](../scans/reviewed/234-cubical.png)

**Figure 3.3** Cubical parabola.

<a id="page-235"></a>

## Page 210

[Original page](../../scans/p0235.png)

<img class="inline-scan" src="../../scans/p0235/i001.png" alt="Original inline notation, page 210" width="61" height="61" style="width:0.763em;height:auto;vertical-align:0.000em"> *The Inverse* <img class="inline-scan" src="../scans/reflow-inline/p0235/i002-1.png" alt="Original inline notation, page 210" width="82" height="78" style="width:1.025em;height:auto;vertical-align:-0.200em"> <i>the</i> <img class="inline-scan" src="../scans/reflow-inline/p0235/i002-3.png" alt="Original inline notation, page 210" width="113" height="78" style="width:1.413em;height:auto;vertical-align:-0.200em"> *Power: the* <img class="inline-scan" src="../scans/reflow-inline/p0235/i003-1.png" alt="Original inline notation, page 210" width="113" height="62" style="width:1.413em;height:auto;vertical-align:-0.025em"> <i>Root</i>

The simplest example is the inverse of the function <img class="inline-scan" src="../scans/reflow-inline/p0235/i004-1.png" alt="Original inline notation, page 210" width="244" height="77" style="width:2.988em;height:auto;vertical-align:-0.220em"> for positive integers <img class="inline-scan" src="../../scans/p0235/i005.png" alt="Original inline notation, page 210" width="69" height="55" style="width:0.845em;height:auto;vertical-align:-0.147em"> at first we assume positive values of <img class="inline-scan" src="../../scans/p0235/i006.png" alt="Original inline notation, page 210" width="62" height="54" style="width:0.759em;height:auto;vertical-align:-0.171em"> hence also <img class="inline-scan" src="../scans/reflow-bands/p0235/b001-0.png" alt="Printed notation, page 210" width="228" height="77" style="width:2.792em;height:auto;vertical-align:-0.212em"> Under these conditions <img class="inline-scan" src="../scans/reflow-bands/p0235/b001-1.png" alt="Printed notation, page 210" width="64" height="81" style="width:0.784em;height:auto;vertical-align:-0.212em"> is always positive, so that for all positive values of <img class="inline-scan" src="../../scans/p0235/i007.png" alt="Original inline notation, page 210" width="40" height="57" style="width:0.490em;height:auto;vertical-align:-0.184em"> we can form the unique inverse function

[![Original typesetting on page 210, passage 2](../../scans/p0235/b002.png)](../../scans/p0235/b002.png)

The derivative of this inverse function is immediately obtained by the above general rule as follows:

[![Original typesetting on page 210, passage 3](../../scans/p0235/b003.png)](../../scans/p0235/b003.png)

If we now change the notation and denote again the independent variable by <img class="inline-scan" src="../../scans/p0235/i009.png" alt="Original inline notation, page 210" width="61" height="55" style="width:0.747em;height:auto;vertical-align:-0.171em"> we may finally write

[![Original typesetting, page 210](../scans/reflow-bands/p0235/b004-0.png)](../scans/reflow-bands/p0235/b004-0.png)

which agrees with the result obtained on <img class="inline-scan" src="../scans/reflow-bands/p0235/b004-1.png" alt="Printed notation, page 210" width="236" height="86" style="width:2.890em;height:auto;vertical-align:-0.310em">

For <img class="inline-scan" src="../scans/reflow-bands/p0235/b004-2.png" alt="Printed notation, page 210" width="227" height="75" style="width:2.780em;height:auto;vertical-align:-0.163em"> the point <img class="inline-scan" src="../scans/reflow-bands/p0235/b004-3.png" alt="Printed notation, page 210" width="208" height="62" style="width:2.547em;height:auto;vertical-align:-0.016em"> requires special consideration. If <img class="inline-scan" src="../scans/reflow-bands/p0235/b004-4.png" alt="Printed notation, page 210" width="45" height="42" style="width:0.551em;height:auto;vertical-align:0.008em"> approaches zero through positive values, <img class="inline-scan" src="../../scans/p0235/i010.png" alt="Original inline notation, page 210" width="334" height="82" style="width:4.090em;height:auto;vertical-align:-0.245em"> will obviously increase beyond all bounds; this corresponds to the fact that for <img class="inline-scan" src="../scans/reflow-bands/p0235/b005-0.png" alt="Printed notation, page 210" width="199" height="70" style="width:2.437em;height:auto;vertical-align:-0.126em"> the derivative of the <img class="inline-scan" src="../scans/reflow-bands/p0235/b005-1.png" alt="Printed notation, page 210" width="115" height="63" style="width:1.408em;height:auto;vertical-align:-0.028em"> power <img class="inline-scan" src="../scans/reflow-bands/p0235/b005-2.png" alt="Printed notation, page 210" width="353" height="83" style="width:4.322em;height:auto;vertical-align:-0.237em"> vanishes at the origin. Geometrically, this means that the curves <img class="inline-scan" src="../scans/reflow-bands/p0235/b005-3.png" alt="Printed notation, page 210" width="646" height="82" style="width:7.910em;height:auto;vertical-align:-0.224em"> touch the <img class="inline-scan" src="../scans/reflow-inline/p0235/i011-1.png" alt="Original printed text, page 210" width="203" height="77" style="width:2.486em;height:auto;vertical-align:-0.196em"> at the origin <img class="inline-scan" src="../scans/reflow-inline/p0235/i012-2.png" alt="Original printed text, page 210" width="107" height="86" style="width:1.310em;height:auto;vertical-align:-0.294em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0235/i012-4.png" alt="Original printed text, page 210" width="404" height="86" style="width:4.947em;height:auto;vertical-align:-0.294em">

It should be noted that for odd values of <img class="inline-scan" src="../scans/reflow-bands/p0235/b006-0.png" alt="Printed notation, page 210" width="42" height="43" style="width:0.514em;height:auto;vertical-align:-0.016em"> the assumption <img class="inline-scan" src="../scans/reflow-bands/p0235/b006-1.png" alt="Printed notation, page 210" width="210" height="71" style="width:2.571em;height:auto;vertical-align:-0.114em"> can be omitted and the function <img class="inline-scan" src="../../scans/p0235/i013.png" alt="Original inline notation, page 210" width="243" height="72" style="width:2.976em;height:auto;vertical-align:-0.208em"> is monotonic and has an

[![Original typesetting on page 210, passage 7](../../scans/p0235/b007.png)](../../scans/p0235/b007.png)

still holds for negative values of <img class="inline-scan" src="../../scans/p0235/i014.png" alt="Original inline notation, page 210" width="60" height="56" style="width:0.735em;height:auto;vertical-align:-0.196em"> but for <img class="inline-scan" src="../../scans/p0235/i015.png" alt="Original inline notation, page 210" width="497" height="74" style="width:6.086em;height:auto;vertical-align:-0.159em"> we have <img class="inline-scan" src="../../scans/p0235/i016.png" alt="Original inline notation, page 210" width="466" height="82" style="width:5.701em;height:auto;vertical-align:-0.245em"> which corresponds to an infinite derivative <img class="inline-scan" src="../../scans/p0235/i017.png" alt="Original inline notation, page 210" width="189" height="83" style="width:2.312em;height:auto;vertical-align:-0.232em"> of the inverse function at the point <img class="inline-scan" src="../../scans/p0235/i018.png" alt="Original inline notation, page 210" width="226" height="74" style="width:2.767em;height:auto;vertical-align:-0.196em">

<img class="inline-scan" src="../scans/reflow-bands/p0235/b008-0.png" alt="Printed notation, page 210" width="229" height="63" style="width:2.863em;height:auto;vertical-align:-0.043em"> <em>Inverse Trigonometric</em> <img class="inline-scan" src="../scans/reflow-bands/p0235/b008-1.png" alt="Printed notation, page 210" width="959" height="64" style="width:11.988em;height:auto;vertical-align:-0.043em">

To form the inverses of the trigonometric functions we once again

[![Original typesetting on page 210, passage 9](../../scans/p0235/b009.png)](../../scans/p0235/b009.png)

from Figs. <img class="inline-scan" src="../scans/reflow-inline/p0235/i019-1.png" alt="Original inline notation, page 210" width="352" height="84" style="width:4.310em;height:auto;vertical-align:-0.306em"> and <img class="inline-scan" src="../scans/reflow-inline/p0235/i019-3.png" alt="Original inline notation, page 210" width="369" height="84" style="width:4.518em;height:auto;vertical-align:-0.306em"> that for each of these functions it

[![Original typesetting on page 210, passage 10](../../scans/p0235/b010.png)](../../scans/p0235/b010.png)

<img class="inline-scan" src="../../scans/p0235/i020.png" alt="Original inline notation, page 210" width="19" height="29" style="width:0.265em;height:auto;vertical-align:0.279em"> The graphical representation will help the reader to overcome the slight difficulties inherent in the discussion of the <img class="inline-scan" src="../scans/p0235/i021.png" alt="Original inline notation, page 210" width="548" height="53" style="width:7.647em;height:auto;vertical-align:-0.042em"> of the inverse functions.

<a id="page-236"></a>

## Page 211

[Original page](../../scans/p0236.png)

is necessary to select a definite interval if we are to speak of a unique inverse; for the lines <img class="inline-scan" src="../scans/reflow-inline/p0236/i002-2.png" alt="Original printed text, page 211" width="204" height="85" style="width:2.377em;height:auto;vertical-align:-0.280em"> parallel to the <img class="inline-scan" src="../scans/reflow-inline/p0236/i003-2.png" alt="Original printed text, page 211" width="204" height="63" style="width:2.377em;height:auto;vertical-align:-0.023em"> cut the curves in an infinite number of points, if at all.

*The Inverse Sine and Cosine*

For the function <img class="inline-scan" src="../scans/reflow-inline/p0236/i005-2.png" alt="Original printed text, page 211" width="350" height="78" style="width:4.078em;height:auto;vertical-align:-0.210em"> for example (Fig. <img class="inline-scan" src="../scans/reflow-inline/p0236/i006-2.png" alt="Original printed text, page 211" width="151" height="88" style="width:1.759em;height:auto;vertical-align:-0.291em"> the derivative *y*′ = cos *x* is positive in the interval −π/2 < *x* < π/2. In this interval *y* = sin *x* has an inverse function which we denote by¹

[![Original equation](../scans/reflow-figures/0236-001-01.png)](../scans/reflow-figures/0236-001-01.png)

[![Figure 3.4](../scans/reflow-figures/0236-001-02.png)](../scans/reflow-figures/0236-001-02.png)

**Figure 3.4** Graph of *y* = sin *x* (principal value indicated by solid curve).

(read <img class="inline-scan" src="../scans/reflow-inline/p0236/i007-2.png" alt="Original inline notation, page 211" width="107" height="78" style="width:1.247em;height:auto;vertical-align:-0.198em"> sine <i>y</i>; this means the angle whose sine has the value <img class="inline-scan" src="../../scans/p0236/i008.png" alt="Original inline notation, page 211" width="89" height="78" style="width:1.037em;height:auto;vertical-align:-0.198em"> This function increases monotonically from <img class="inline-scan" src="../scans/reflow-inline/p0236/i009-1.png" alt="Original inline notation, page 211" width="188" height="85" style="width:2.190em;height:auto;vertical-align:-0.221em"> to <img class="inline-scan" src="../scans/reflow-inline/p0236/i009-3.png" alt="Original inline notation, page 211" width="407" height="85" style="width:4.742em;height:auto;vertical-align:-0.221em"> traverses the interval <img class="inline-scan" src="../scans/reflow-bands/p0236/b002-0.png" alt="Printed notation, page 211" width="383" height="72" style="width:4.462em;height:auto;vertical-align:-0.121em"> If we wish to emphasize that we are considering the inverse function of the sine in this particular interval, we speak of the *principal value* of the <img class="inline-scan" src="../../scans/p0236/i010.png" alt="Original inline notation, page 211" width="107" height="43" style="width:1.247em;height:auto;vertical-align:-0.012em"> sine. For some other interval in which <img class="inline-scan" src="../scans/reflow-bands/p0236/b003-0.png" alt="Printed notation, page 211" width="162" height="65" style="width:1.887em;height:auto;vertical-align:-0.039em"> is monotonic, for example, the interval <img class="inline-scan" src="../scans/reflow-bands/p0236/b003-1.png" alt="Printed notation, page 211" width="661" height="85" style="width:7.701em;height:auto;vertical-align:-0.225em"> we obtain another inverse or *"branch"* of the <img class="inline-scan" src="../../scans/p0236/i011.png" alt="Original inline notation, page 211" width="107" height="43" style="width:1.247em;height:auto;vertical-align:-0.012em"> sine; without the exact statement of the interval in which the values of the inverse function should lie, the symbol <img class="inline-scan" src="../../scans/p0236/i012.png" alt="Original inline notation, page 211" width="106" height="43" style="width:1.235em;height:auto;vertical-align:-0.012em"> sine means not one well-defined function but, in fact, denotes an *infinite* number of <img class="inline-scan" src="../scans/p0236/i013.png" alt="Original inline notation, page 211" width="264" height="65" style="width:3.076em;height:auto;vertical-align:-0.023em">

The <img class="inline-scan" src="../scans/reflow-bands/p0236/b004-0.png" alt="Printed notation, page 211" width="1000" height="79" style="width:11.651em;height:auto;vertical-align:-0.180em"> is described by the statement: To anyone value <img class="inline-scan" src="../../scans/p0236/i014.png" alt="Original inline notation, page 211" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.186em"> of the sine there corresponds not only a specific angle <img class="inline-scan" src="../../scans/p0236/i015.png" alt="Original inline notation, page 211" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.023em"> but also any angle of the form <img class="inline-scan" src="../scans/reflow-bands/p0236/b005-0.png" alt="Printed notation, page 211" width="980" height="81" style="width:11.417em;height:auto;vertical-align:-0.203em"> where <img class="inline-scan" src="../scans/reflow-bands/p0236/b005-1.png" alt="Printed notation, page 211" width="48" height="64" style="width:0.559em;height:auto;vertical-align:-0.016em"> is any integer <img class="inline-scan" src="../scans/reflow-inline/p0236/i016-2.png" alt="Original printed text, page 211" width="109" height="85" style="width:1.270em;height:auto;vertical-align:-0.245em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0236/i016-4.png" alt="Original printed text, page 211" width="152" height="85" style="width:1.771em;height:auto;vertical-align:-0.245em">

[![Original typesetting on page 211, passage 6](../../scans/p0236/b006.png)](../../scans/p0236/b006.png)

<img class="inline-scan" src="../../scans/p0236/i017.png" alt="Original inline notation, page 211" width="21" height="30" style="width:0.290em;height:auto;vertical-align:0.276em"> The symbolic notation <img class="inline-scan" src="../../scans/p0236/i018.png" alt="Original inline notation, page 211" width="338" height="63" style="width:4.662em;height:auto;vertical-align:-0.152em"> is also used where there is no danger of confusion with the *reciprocal* function <img class="inline-scan" src="../../scans/p0236/i019.png" alt="Original inline notation, page 211" width="206" height="66" style="width:2.841em;height:auto;vertical-align:-0.166em">

<img class="inline-scan" src="../../scans/p0236/i020.png" alt="Original inline notation, page 211" width="21" height="30" style="width:0.290em;height:auto;vertical-align:0.290em"> Sometimes loosely called a multiple-valued function.

<a id="page-237"></a>

## Page 212

[Original page](../../scans/p0237.png)

[![Figure 3.5](../scans/reflow-figures/0237-001-01.png)](../scans/reflow-figures/0237-001-01.png)

**Figure 3.5** Graph of *y* = arc sin *x* (principal value indicated by solid curve).

The derivative of the function <img class="inline-scan" src="../../scans/p0237/i001.png" alt="Original inline notation, page 212" width="458" height="76" style="width:5.442em;height:auto;vertical-align:-0.178em"> is obtained from <img class="inline-scan" src="../../scans/p0237/i002.png" alt="Original inline notation, page 212" width="239" height="85" style="width:2.840em;height:auto;vertical-align:-0.285em"> as follows:

[![Original typesetting on page 212, passage 2](../../scans/p0237/b002.png)](../../scans/p0237/b002.png)

where the square root is to be taken as positive if we confine ourselves to the first interval mentioned, that is, <img class="inline-scan" src="../scans/reflow-bands/p0237/b003-0.png" alt="Printed notation, page 212" width="647" height="84" style="width:7.687em;height:auto;vertical-align:-0.195em">

Finally, we change the name of the independent variable from <i>y</i> to the commonly used <i>x</i> (Fig. <img class="inline-scan" src="../scans/reflow-inline/p0237/i004-3.png" alt="Original inline notation, page 212" width="157" height="84" style="width:1.865em;height:auto;vertical-align:-0.261em"> then the derivative of <img class="inline-scan" src="../scans/reflow-inline/p0237/i005-1.png" alt="Original inline notation, page 212" width="321" height="63" style="width:3.814em;height:auto;vertical-align:-0.012em"> is

[![Original typesetting on page 212, passage 4](../../scans/p0237/b004.png)](../../scans/p0237/b004.png)

substitution of <img class="inline-scan" src="../scans/reflow-inline/p0237/i006-1.png" alt="Original inline notation, page 212" width="181" height="62" style="width:2.525em;height:auto;vertical-align:-0.140em"> for <i>x</i>, we should have had to use the negative square root since <img class="inline-scan" src="../scans/reflow-inline/p0237/i007-2.png" alt="Original inline notation, page 212" width="149" height="52" style="width:2.079em;height:auto;vertical-align:-0.014em"> is negative in this interval.

<a id="page-238"></a>

## Page 213

[Original page](../../scans/p0238.png)

expressed by

[![Original equation](../scans/reflow-figures/0238-001-01.png)](../scans/reflow-figures/0238-001-01.png)

Here it is assumed that arc sine is the principal value which lies between −π/2 and +π/2, and the square root sign is chosen positive.

[![Figure 3.6](../scans/reflow-figures/0238-001-02.png)](../scans/reflow-figures/0238-001-02.png)

**Figure 3.6** Graph of *y* = arc cos *x* (principal value indicated by solid curve).

For the inverse function of <img class="inline-scan" src="../../scans/p0238/i001.png" alt="Original inline notation, page 213" width="362" height="57" style="width:4.217em;height:auto;vertical-align:-0.175em"> denoted (after again interchanging the names <i>x</i> and <img class="inline-scan" src="../scans/reflow-inline/p0238/i002-3.png" alt="Original inline notation, page 213" width="66" height="84" style="width:0.769em;height:auto;vertical-align:-0.256em"> by <img class="inline-scan" src="../scans/reflow-inline/p0238/i002-5.png" alt="Original inline notation, page 213" width="344" height="84" style="width:4.008em;height:auto;vertical-align:-0.256em"> we obtain the formula

[![Original typesetting on page 213, passage 2](../../scans/p0238/b002.png)](../../scans/p0238/b002.png)

in exactly the same way. Here we take the negative sign of the root if the value of <img class="inline-scan" src="../../scans/p0238/i003.png" alt="Original inline notation, page 213" width="302" height="44" style="width:3.518em;height:auto;vertical-align:-0.035em"> is taken in the interval between 0 and <img class="inline-scan" src="../scans/reflow-inline/p0238/i004-3.png" alt="Original inline notation, page 213" width="50" height="63" style="width:0.583em;height:auto;vertical-align:0.000em"> (not, as in the case of <img class="inline-scan" src="../scans/reflow-bands/p0238/b003-0.png" alt="Printed notation, page 213" width="317" height="77" style="width:3.693em;height:auto;vertical-align:-0.190em"> between <img class="inline-scan" src="../scans/reflow-bands/p0238/b003-1.png" alt="Printed notation, page 213" width="1079" height="88" style="width:12.571em;height:auto;vertical-align:-0.248em">

<a id="page-239"></a>

## Page 214

[Original page](../../scans/p0239.png)

The derivatives become infinite on approaching the end points <img class="inline-scan" src="../scans/reflow-bands/p0239/b001-0.png" alt="Printed notation, page 214" width="783" height="79" style="width:9.035em;height:auto;vertical-align:-0.178em"> corresponding to the fact that the graphs of the inverse sine and inverse cosine have vertical tangents at these points.

*Inverse Tangent and Cotangent*

We treat the inverse functions of the tangent and cotangent in an analogous way. The function *y* = tan *x*, having an everywhere positive derivative 1/cos² *x* for *x* ≠ π/2 + *k*π, has a unique inverse in the interval <img class="inline-scan" src="../../scans/p0239/i001.png" alt="Original inline notation, page 214" width="618" height="83" style="width:7.131em;height:auto;vertical-align:-0.173em"> We call this inverse function (the Principal Branch of) <img class="inline-scan" src="../scans/reflow-inline/p0239/i003-2.png" alt="Original printed text, page 214" width="490" height="78" style="width:5.654em;height:auto;vertical-align:-0.173em"> We see at once from Fig. <img class="inline-scan" src="../scans/reflow-inline/p0239/i005-2.png" alt="Original printed text, page 214" width="99" height="84" style="width:1.142em;height:auto;vertical-align:-0.288em"> that

[![Figure 3.7](../scans/reflow-figures/0239-002-01.png)](../scans/reflow-figures/0239-002-01.png)

**Figure 3.7** Graph of *y* = arc tan *x* (solid curve for principal value).

for each <img class="inline-scan" src="../scans/reflow-bands/p0239/b003-0.png" alt="Printed notation, page 214" width="44" height="41" style="width:0.508em;height:auto;vertical-align:0.018em"> we could have chosen instead of <img class="inline-scan" src="../scans/reflow-bands/p0239/b003-1.png" alt="Printed notation, page 214" width="44" height="59" style="width:0.508em;height:auto;vertical-align:-0.189em"> any of the values <img class="inline-scan" src="../scans/reflow-bands/p0239/b003-2.png" alt="Printed notation, page 214" width="266" height="78" style="width:3.069em;height:auto;vertical-align:-0.212em"> (where <i>k</i> is an integer). Similarly, the function <img class="inline-scan" src="../scans/reflow-inline/p0239/i008-2.png" alt="Original printed text, page 214" width="339" height="78" style="width:3.912em;height:auto;vertical-align:-0.196em"> has an inverse <img class="inline-scan" src="../scans/reflow-inline/p0239/i010-1.png" alt="Original printed text, page 214" width="471" height="77" style="width:5.435em;height:auto;vertical-align:-0.185em"> which is uniquely determined if we require that its value shall lie in the interval from 0 to <img class="inline-scan" src="../scans/reflow-inline/p0239/i014-3.png" alt="Original inline notation, page 214" width="76" height="73" style="width:0.877em;height:auto;vertical-align:-0.115em"> otherwise the many-valuedness of <img class="inline-scan" src="../../scans/p0239/i015.png" alt="Original inline notation, page 214" width="302" height="55" style="width:3.485em;height:auto;vertical-align:-0.023em"> is the same as for <img class="inline-scan" src="../../scans/p0239/i016.png" alt="Original inline notation, page 214" width="322" height="55" style="width:3.715em;height:auto;vertical-align:-0.012em">

The differentiation formulas are as follows:

[![Original typesetting on page 214, passage 4](../../scans/p0239/b004.png)](../../scans/p0239/b004.png)

<a id="page-240"></a>

## Page 215

[Original page](../../scans/p0240.png)

or finally, if we denote again the independent variable by <img class="inline-scan" src="../../scans/p0240/i001.png" alt="Original inline notation, page 215" width="63" height="55" style="width:0.756em;height:auto;vertical-align:-0.168em">

[![Original typesetting on page 215, passage 1](../../scans/p0240/b001.png)](../../scans/p0240/b001.png)

<img class="inline-scan" src="../scans/p0240/i002.png" alt="Original inline notation, page 215" width="61" height="62" style="width:0.747em;height:auto;vertical-align:-0.024em"> *The Corresponding Integral Formulas*

Expressed in terms of indefinite integrals, the formulas which we have just derived are written as follows:

[![Original typesetting on page 215, passage 2](../../scans/p0240/b002.png)](../../scans/p0240/b002.png)

Although the two formulas on each line express different functions by identical indefinite integrals, they do not contradict each other. In fact, they illustrate what we learned earlier (see Section <img class="inline-scan" src="../../scans/p0240/i003.png" alt="Original inline notation, page 215" width="147" height="78" style="width:1.764em;height:auto;vertical-align:-0.216em"> that all indefinite integrals of the same function differ only by constants; here

[![Original typesetting on page 215, passage 3](../../scans/p0240/b003.png)](../../scans/p0240/b003.png)

The formulas for indefinite integrals may immediately be put to use for finding definite integrals, as on <img class="inline-scan" src="../scans/p0240/i004.png" alt="Original inline notation, page 215" width="239" height="84" style="width:2.868em;height:auto;vertical-align:-0.276em"> In particular,

[![Original typesetting on page 215, passage 4](../../scans/p0240/b004.png)](../../scans/p0240/b004.png)

obtain the remarkable formula

[![Original typesetting on page 215, passage 5](../../scans/p0240/b005.png)](../../scans/p0240/b005.png)

The number <img class="inline-scan" src="../../scans/p0240/i005.png" alt="Original inline notation, page 215" width="68" height="48" style="width:0.816em;height:auto;vertical-align:-0.168em"> which originally arose from the consideration of the circle, is brought by this formula into a very simple relationship with the rational function <img class="inline-scan" src="../scans/reflow-bands/p0240/b006-0.png" alt="Printed notation, page 215" width="368" height="84" style="width:4.416em;height:auto;vertical-align:-0.233em"> and represents the area indicated in Fig. <img class="inline-scan" src="../scans/reflow-bands/p0240/b006-1.png" alt="Printed notation, page 215" width="121" height="62" style="width:1.452em;height:auto;vertical-align:-0.041em"> This formula for <img class="inline-scan" src="../scans/reflow-bands/p0240/b006-2.png" alt="Printed notation, page 215" width="71" height="50" style="width:0.852em;height:auto;vertical-align:-0.173em"> to which we shall return later <img class="inline-scan" src="../scans/reflow-bands/p0240/b006-3.png" alt="Printed notation, page 215" width="286" height="88" style="width:3.432em;height:auto;vertical-align:-0.305em"> constitutes one of the early triumphs of the power of calculus.

More generally, the integral formulas of this section permit us to define the trigonometric functions purely analytically, without any reference to geometric objects such as triangles or circles. For example,

<a id="page-241"></a>

## Page 216

[Original page](../../scans/p0241.png)

the relation between an angle <i>y</i> and its tangent <img class="inline-scan" src="../scans/reflow-inline/p0241/i003-2.png" alt="Original printed text, page 216" width="361" height="86" style="width:4.206em;height:auto;vertical-align:-0.291em"> is com- pletely described by the equation

[![Original typesetting on page 216, passage 1](../../scans/p0241/b001.png)](../../scans/p0241/b001.png)

(at least for <img class="inline-scan" src="../../scans/p0241/i004.png" alt="Original inline notation, page 216" width="645" height="82" style="width:7.515em;height:auto;vertical-align:-0.198em"> With this relation we may now *define* without appeal to intuition a numerical value for the angle <img class="inline-scan" src="../../scans/p0241/i005.png" alt="Original inline notation, page 216" width="42" height="57" style="width:0.489em;height:auto;vertical-align:-0.198em"> in a right triangle with sides *a* (adjacent) and *b* (opposite) for which *b*/*a* = *x*.

[![Figure 3.8](../scans/reflow-figures/0241-002-01.png)](../scans/reflow-figures/0241-002-01.png)

**Figure 3.8** π/2 illustrated by an area.

Such an analytic definition in terms of numerical quantities makes the use of angles and trigonometric functions legitimate in higher analysis irrespective of a definition by geometrical construction.

<img class="inline-scan" src="../../scans/p0241/i006.png" alt="Original inline notation, page 216" width="57" height="41" style="width:0.705em;height:auto;vertical-align:-0.037em"> *Derivative and Integral of the Exponential Function*

In Chapter <img class="inline-scan" src="../../scans/p0241/i007.png" alt="Original inline notation, page 216" width="325" height="91" style="width:3.786em;height:auto;vertical-align:-0.268em"> we introduced the exponential function as the inverse of the logarithm. Precisely speaking the relations <img class="inline-scan" src="../scans/reflow-inline/p0241/i008-1.png" alt="Original inline notation, page 216" width="230" height="78" style="width:2.679em;height:auto;vertical-align:-0.175em"> and <img class="inline-scan" src="../../scans/p0241/i009.png" alt="Original inline notation, page 216" width="339" height="82" style="width:3.950em;height:auto;vertical-align:-0.280em"> were thus defined to be equivalent. Consequently their derivatives satisfy the relation <img class="inline-scan" src="../../scans/p0241/i010.png" alt="Original inline notation, page 216" width="512" height="84" style="width:5.965em;height:auto;vertical-align:-0.268em">

[![Original typesetting on page 216, passage 3](../../scans/p0241/b003.png)](../../scans/p0241/b003.png)

Hence *the exponential function is equal to its derivative:*

[![Original typesetting on page 216, passage 4](../../scans/p0241/b004.png)](../../scans/p0241/b004.png)

<a id="page-242"></a>

## Page 217

[Original page](../../scans/p0242.png)

More generally, for any positive <img class="inline-scan" src="../scans/reflow-bands/p0242/b001-0.png" alt="Printed notation, page 217" width="43" height="45" style="width:0.501em;height:auto;vertical-align:-0.040em"> the function <img class="inline-scan" src="../scans/reflow-bands/p0242/b001-1.png" alt="Printed notation, page 217" width="240" height="75" style="width:2.796em;height:auto;vertical-align:-0.214em"> has as its inverse

[![Original typesetting on page 217, passage 2](../../scans/p0242/b002.png)](../../scans/p0242/b002.png)

and the derivative of <img class="inline-scan" src="../scans/reflow-inline/p0242/i001-1.png" alt="Original inline notation, page 217" width="69" height="62" style="width:0.804em;height:auto;vertical-align:-0.012em"> is

[![Original typesetting on page 217, passage 3](../../scans/p0242/b003.png)](../../scans/p0242/b003.png)

Thus for any positive constant <img class="inline-scan" src="../../scans/p0242/i002.png" alt="Original inline notation, page 217" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.023em"> the derivative of the function <img class="inline-scan" src="../scans/p0242/i003.png" alt="Original inline notation, page 217" width="238" height="73" style="width:2.773em;height:auto;vertical-align:-0.210em"> is proportional to the function itself. The factor of proportionality <img class="inline-scan" src="../scans/reflow-inline/p0242/i004-1.png" alt="Original inline notation, page 217" width="173" height="85" style="width:2.016em;height:auto;vertical-align:-0.280em"> is 1 when <i>a</i> is the number <img class="inline-scan" src="../scans/p0242/i005.png" alt="Original inline notation, page 217" width="455" height="82" style="width:5.301em;height:auto;vertical-align:-0.256em"> we shall show conversely that any function which is proportional to its derivative must be of the form <img class="inline-scan" src="../scans/reflow-bands/p0242/b004-0.png" alt="Printed notation, page 217" width="290" height="76" style="width:3.379em;height:auto;vertical-align:-0.226em"> where <img class="inline-scan" src="../scans/reflow-bands/p0242/b004-1.png" alt="Printed notation, page 217" width="36" height="43" style="width:0.419em;height:auto;vertical-align:-0.028em"> denotes a constant factor.

By the fundamental theorem of calculus we can again translate the formulas for the derivatives <img class="inline-scan" src="../../scans/p0242/i006.png" alt="Original inline notation, page 217" width="161" height="61" style="width:1.876em;height:auto;vertical-align:-0.023em"> and of <img class="inline-scan" src="../../scans/p0242/i007.png" alt="Original inline notation, page 217" width="71" height="57" style="width:0.827em;height:auto;vertical-align:-0.023em"> into formulas for indefinite integrals:

[![Original typesetting, page 217](../scans/reflow-bands/p0242/b005-0.png)](../scans/reflow-bands/p0242/b005-0.png)

### 3.3 Differentiation of Composite Functions {#chapter-03-s4}

[![Original typesetting on page 217, passage 6](../../scans/p0242/b006.png)](../../scans/p0242/b006.png)

The preceding rules allow us to find the derivatives of functions that are obtained as rational expressions in terms of functions with already known derivatives. To find explicit expressions for the derivatives of other functions occurring in analysis we must go further by deriving a general rule for the differentiation of composite or compound functions. We are confronted quite often with functions <img class="inline-scan" src="../scans/p0242/i008.png" alt="Original inline notation, page 217" width="152" height="85" style="width:1.771em;height:auto;vertical-align:-0.268em"> built by the process of composition of simpler ones (see Chapter 1, p. 52): <i>f</i>(<i>x</i>) = <i>g</i>(<i>ϕ</i>(<i>x</i>)), where <img class="inline-scan" src="../scans/reflow-inline/p0242/i010-2.png" alt="Original inline notation, page 217" width="141" height="84" style="width:1.643em;height:auto;vertical-align:-0.221em"> is defined in a closed interval <img class="inline-scan" src="../scans/p0242/i011.png" alt="Original inline notation, page 217" width="371" height="76" style="width:4.322em;height:auto;vertical-align:-0.151em"> and has there the range <img class="inline-scan" src="../scans/reflow-inline/p0242/i012-2.png" alt="Original printed text, page 217" width="405" height="88" style="width:4.718em;height:auto;vertical-align:-0.280em"> and where <img class="inline-scan" src="../scans/reflow-inline/p0242/i013-2.png" alt="Original printed text, page 217" width="151" height="88" style="width:1.759em;height:auto;vertical-align:-0.268em"> is defined in this latter interval.

In this connection it is useful to remember the interpretation of functions as "operators" or mappings. As in Chapter <img class="inline-scan" src="../../scans/p0242/i016.png" alt="Original inline notation, page 217" width="53" height="73" style="width:0.617em;height:auto;vertical-align:-0.128em"> we write the composite function simply as

[![Original typesetting on page 217, passage 7](../../scans/p0242/b007.png)](../../scans/p0242/b007.png)

and call <img class="inline-scan" src="../../scans/p0242/i017.png" alt="Original inline notation, page 217" width="96" height="88" style="width:1.118em;height:auto;vertical-align:-0.256em"> the (symbolic) "product" of the operators or mappings

[![Original typesetting on page 217, passage 8](../../scans/p0242/b008.png)](../../scans/p0242/b008.png)

<a id="page-243"></a>

## Page 218

[Original page](../../scans/p0243.png)

[![Original typesetting on page 218, passage 1](../../scans/p0243/b001.png)](../../scans/p0243/b001.png)

For functions <i>g</i> and <img class="inline-scan" src="../scans/reflow-inline/p0243/i001-3.png" alt="Original inline notation, page 218" width="47" height="86" style="width:0.575em;height:auto;vertical-align:-0.257em"> which are continuous in their respective intervals of definition the compound function <img class="inline-scan" src="../../scans/p0243/i002.png" alt="Original inline notation, page 218" width="511" height="87" style="width:6.257em;height:auto;vertical-align:-0.294em"> is continuous as well (see Chapter <img class="inline-scan" src="../../scans/p0243/i003.png" alt="Original inline notation, page 218" width="301" height="85" style="width:3.686em;height:auto;vertical-align:-0.306em">

[![Original typesetting on page 218, passage 2](../../scans/p0243/b002.png)](../../scans/p0243/b002.png)

The functions <img class="inline-scan" src="../scans/reflow-inline/p0243/i004-1.png" alt="Original inline notation, page 218" width="141" height="87" style="width:1.727em;height:auto;vertical-align:-0.282em"> and <img class="inline-scan" src="../scans/reflow-inline/p0243/i004-3.png" alt="Original inline notation, page 218" width="149" height="87" style="width:1.825em;height:auto;vertical-align:-0.282em"> are now assumed to be not only continuous but differentiable. We then have the following fundamental theorem, the *chain rule of differentiation:*

<img class="inline-scan" src="../scans/reflow-bands/p0243/b003-0.png" alt="Printed notation, page 218" width="127" height="64" style="width:1.588em;height:auto;vertical-align:-0.005em"> <em>function</em> <img class="inline-scan" src="../scans/reflow-bands/p0243/b003-1.png" alt="Printed notation, page 218" width="598" height="90" style="width:7.475em;height:auto;vertical-align:-0.293em"> <em>differentiable,</em> <img class="inline-scan" src="../scans/reflow-bands/p0243/b003-2.png" alt="Printed notation, page 218" width="229" height="67" style="width:2.863em;height:auto;vertical-align:-0.043em"> <em>derivative</em> <img class="inline-scan" src="../scans/reflow-bands/p0243/b003-3.png" alt="Printed notation, page 218" width="55" height="61" style="width:0.688em;height:auto;vertical-align:-0.043em"> <em>given</em>

<i>by the equation</i>

[![Original typesetting on page 218, passage 4](../../scans/p0243/b004.png)](../../scans/p0243/b004.png)

or, in Leibnitz's notation,

[![Original typesetting on page 218, passage 5](../../scans/p0243/b005.png)](../../scans/p0243/b005.png)

*Therefore the derivative of* <img class="inline-scan" src="../../scans/p0243/i006.png" alt="Original inline notation, page 218" width="40" height="41" style="width:0.500em;height:auto;vertical-align:-0.025em"> *compound function is the product of* <i>the</i> *derivatives of its constituent functions.* Or: *The derivative of the symbolic* *product of functions is the actual product of their derivatives with respect* *to their corresponding independent variables.*

Intuitively, this chain rule is very plausible. The quantity <img class="inline-scan" src="../../scans/p0243/i008.png" alt="Original inline notation, page 218" width="258" height="84" style="width:3.159em;height:auto;vertical-align:-0.245em"> <img class="inline-scan" src="../../scans/p0243/i009.png" alt="Original inline notation, page 218" width="371" height="84" style="width:4.543em;height:auto;vertical-align:-0.245em"> is the local ratio in which small intervals are magnified by the mapping <img class="inline-scan" src="../scans/reflow-inline/p0243/i010-1.png" alt="Original inline notation, page 218" width="66" height="87" style="width:0.808em;height:auto;vertical-align:-0.282em"> Similarly, <img class="inline-scan" src="../scans/reflow-inline/p0243/i010-3.png" alt="Original inline notation, page 218" width="172" height="87" style="width:2.106em;height:auto;vertical-align:-0.282em"> is the magnification given by the mapping <i>g</i>. Applying first <img class="inline-scan" src="../../scans/p0243/i012.png" alt="Original inline notation, page 218" width="48" height="84" style="width:0.588em;height:auto;vertical-align:-0.233em"> and then <img class="inline-scan" src="../../scans/p0243/i013.png" alt="Original inline notation, page 218" width="47" height="64" style="width:0.576em;height:auto;vertical-align:-0.269em"> results in magnifying an <img class="inline-scan" src="../scans/reflow-inline/p0243/i014-1.png" alt="Original inline notation, page 218" width="334" height="84" style="width:4.090em;height:auto;vertical-align:-0.233em"> first <img class="inline-scan" src="../scans/reflow-inline/p0243/i014-3.png" alt="Original inline notation, page 218" width="384" height="84" style="width:4.702em;height:auto;vertical-align:-0.233em"> then enlarging the resulting <img class="inline-scan" src="../../scans/p0243/i015.png" alt="Original inline notation, page 218" width="583" height="87" style="width:7.139em;height:auto;vertical-align:-0.257em"> resulting in a total magnification ratio of <img class="inline-scan" src="../../scans/p0243/i016.png" alt="Original inline notation, page 218" width="138" height="87" style="width:1.690em;height:auto;vertical-align:-0.269em"> which must be the magnification ratio for the composite <img class="inline-scan" src="../scans/p0243/i017.png" alt="Original inline notation, page 218" width="598" height="88" style="width:7.322em;height:auto;vertical-align:-0.282em">

The theorem follows very easily from the definition of the derivative. In fact, it becomes intuitively almost obvious if we assume <img class="inline-scan" src="../scans/reflow-bands/p0243/b006-0.png" alt="Printed notation, page 218" width="334" height="86" style="width:4.090em;height:auto;vertical-align:-0.238em">

[![Original typesetting, page 218](../scans/reflow-bands/p0243/b006-1.png)](../scans/reflow-bands/p0243/b006-1.png)

we have by the mean value theorem

[![Original typesetting, page 218](../scans/reflow-bands/p0243/b007-0.png)](../scans/reflow-bands/p0243/b007-0.png)

which is a meaningful identity because <img class="inline-scan" src="../scans/reflow-bands/p0243/b007-1.png" alt="Printed notation, page 218" width="855" height="88" style="width:10.469em;height:auto;vertical-align:-0.212em"> for <img class="inline-scan" src="../../scans/p0243/i018.png" alt="Original inline notation, page 218" width="296" height="75" style="width:3.624em;height:auto;vertical-align:-0.184em"> that is, for <img class="inline-scan" src="../../scans/p0243/i019.png" alt="Original inline notation, page 218" width="290" height="59" style="width:3.551em;height:auto;vertical-align:-0.220em"> therefore for <img class="inline-scan" src="../../scans/p0243/i020.png" alt="Original inline notation, page 218" width="264" height="65" style="width:3.233em;height:auto;vertical-align:-0.012em"> the difference quotients tend to the respective derivatives and the theorem is proved.

<a id="page-244"></a>

## Page 219

[Original page](../../scans/p0244.png)

To avoid the explicit assumption <img class="inline-scan" src="../../scans/p0244/i001.png" alt="Original inline notation, page 219" width="332" height="84" style="width:3.831em;height:auto;vertical-align:-0.219em"> we can dispense with the division by <img class="inline-scan" src="../scans/p0244/i002.png" alt="Original inline notation, page 219" width="108" height="84" style="width:1.246em;height:auto;vertical-align:-0.219em"> in the following slightly more subtle manner:

From the assumption of differentiability of <img class="inline-scan" src="../../scans/p0244/i003.png" alt="Original inline notation, page 219" width="149" height="88" style="width:1.719em;height:auto;vertical-align:-0.254em"> at the point <img class="inline-scan" src="../scans/reflow-inline/p0244/i004-1.png" alt="Original inline notation, page 219" width="48" height="85" style="width:0.554em;height:auto;vertical-align:-0.219em"> we

[![Original typesetting on page 219, passage 1](../../scans/p0244/b001.png)](../../scans/p0244/b001.png)

fixed <img class="inline-scan" src="../scans/reflow-inline/p0244/i005-2.png" alt="Original printed text, page 219" width="48" height="85" style="width:0.554em;height:auto;vertical-align:-0.196em"> and <img class="inline-scan" src="../scans/reflow-inline/p0244/i005-4.png" alt="Original printed text, page 219" width="274" height="85" style="width:3.162em;height:auto;vertical-align:-0.196em"> has the limit zero for <img class="inline-scan" src="../scans/reflow-inline/p0244/i007-2.png" alt="Original printed text, page 219" width="292" height="85" style="width:3.369em;height:auto;vertical-align:-0.196em"> If we <i>define</i> <img class="inline-scan" src="../scans/reflow-inline/p0244/i008-2.png" alt="Original printed text, page 219" width="199" height="86" style="width:2.296em;height:auto;vertical-align:-0.254em"> for <img class="inline-scan" src="../scans/reflow-inline/p0244/i009-2.png" alt="Original inline notation, page 219" width="292" height="85" style="width:3.369em;height:auto;vertical-align:-0.219em"> we have without restriction on <img class="inline-scan" src="../scans/p0244/i010.png" alt="Original inline notation, page 219" width="107" height="86" style="width:1.235em;height:auto;vertical-align:-0.231em">

[![Original typesetting on page 219, passage 2](../../scans/p0244/b002.png)](../../scans/p0244/b002.png)

Similarly for fixed <i>x</i>,

[![Original typesetting on page 219, passage 3](../../scans/p0244/b003.png)](../../scans/p0244/b003.png)

which proves the chain rule.

By successive application of our rule we immediately extend it to functions arising from the *composition of more than two functions.* If, for example,

[![Original typesetting, page 219](../scans/reflow-bands/p0244/b004-0.png)](../scans/reflow-bands/p0244/b004-0.png)

then <img class="inline-scan" src="../scans/reflow-bands/p0244/b004-1.png" alt="Printed notation, page 219" width="765" height="89" style="width:8.827em;height:auto;vertical-align:-0.259em"> is a compound function of <img class="inline-scan" src="../scans/reflow-bands/p0244/b004-2.png" alt="Printed notation, page 219" width="72" height="58" style="width:0.831em;height:auto;vertical-align:-0.166em"> its derivative is given by the rule

[![Original typesetting on page 219, passage 5](../../scans/p0244/b005.png)](../../scans/p0244/b005.png)

similar relations are true for functions that are compounded of an arbitrary number of functions.

*Higher Derivatives of* <img class="inline-scan" src="../../scans/p0244/i013.png" alt="Original inline notation, page 219" width="38" height="39" style="width:0.483em;height:auto;vertical-align:0.025em"> *Composite Function.* <img class="inline-scan" src="../../scans/p0244/i014.png" alt="Original inline notation, page 219" width="376" height="80" style="width:4.775em;height:auto;vertical-align:-0.279em"> can be found easily by repeated application of the chain rule and the preceding rules:

[![Original typesetting on page 219, passage 6](../../scans/p0244/b006.png)](../../scans/p0244/b006.png)

Analogous formulas for <img class="inline-scan" src="../../scans/p0244/i015.png" alt="Original inline notation, page 219" width="95" height="67" style="width:1.188em;height:auto;vertical-align:-0.138em"> etc., can be derived successively.

<a id="page-245"></a>

## Page 220

[Original page](../../scans/p0245.png)

Finally, let us examine the *composition of two functions inverse* to each other. The function <img class="inline-scan" src="../scans/reflow-bands/p0245/b001-0.png" alt="Printed notation, page 220" width="142" height="86" style="width:1.704em;height:auto;vertical-align:-0.281em"> is the inverse of <img class="inline-scan" src="../scans/reflow-bands/p0245/b001-1.png" alt="Printed notation, page 220" width="1009" height="91" style="width:12.108em;height:auto;vertical-align:-0.305em">

[![Original typesetting, page 220](../scans/reflow-bands/p0245/b001-2.png)](../scans/reflow-bands/p0245/b001-2.png)

which is exactly the result of Section <img class="inline-scan" src="../../scans/p0245/i001.png" alt="Original inline notation, page 220" width="391" height="83" style="width:4.692em;height:auto;vertical-align:-0.288em">

*Examples.* As a simple but important example of an application of the chain rule we differentiate <img class="inline-scan" src="../scans/reflow-bands/p0245/b002-0.png" alt="Printed notation, page 220" width="358" height="81" style="width:4.296em;height:auto;vertical-align:-0.232em"> for an arbitrary real power <img class="inline-scan" src="../scans/reflow-bands/p0245/b002-1.png" alt="Printed notation, page 220" width="63" height="42" style="width:0.756em;height:auto;vertical-align:-0.040em"> In Chapter <img class="inline-scan" src="../../scans/p0245/i002.png" alt="Original inline notation, page 220" width="326" height="84" style="width:3.912em;height:auto;vertical-align:-0.288em"> we defined

[![Original typesetting on page 220, passage 3](../../scans/p0245/b003.png)](../../scans/p0245/b003.png)

Now <img class="inline-scan" src="../scans/reflow-inline/p0245/i003-2.png" alt="Original inline notation, page 220" width="67" height="61" style="width:0.804em;height:auto;vertical-align:-0.024em"> is the compound function <img class="inline-scan" src="../../scans/p0245/i004.png" alt="Original inline notation, page 220" width="379" height="90" style="width:4.548em;height:auto;vertical-align:-0.276em"> Applying the chain rule we obtain the general formula

[![Original typesetting, page 220](../scans/reflow-bands/p0245/b004-0.png)](../scans/reflow-bands/p0245/b004-0.png)

hence

[![Original typesetting, page 220](../scans/reflow-bands/p0245/b004-1.png)](../scans/reflow-bands/p0245/b004-1.png)

a result we could prove only with some difficulty had we attempted to proceed directly from the definition of <img class="inline-scan" src="../../scans/p0245/i005.png" alt="Original inline notation, page 220" width="66" height="52" style="width:0.792em;height:auto;vertical-align:0.000em"> for irrational <img class="inline-scan" src="../../scans/p0245/i006.png" alt="Original inline notation, page 220" width="41" height="39" style="width:0.492em;height:auto;vertical-align:-0.012em"> as the limit of powers with rational exponents.

An immediate consequence of this differentiation is, again, the

[![Original typesetting on page 220, passage 5](../../scans/p0245/b005.png)](../../scans/p0245/b005.png)

As a second example, we consider

[![Original typesetting on page 220, passage 6](../../scans/p0245/b006.png)](../../scans/p0245/b006.png)

<a id="page-246"></a>

## Page 221

[Original page](../../scans/p0246.png)

[![Original typesetting on page 221, passage 1](../../scans/p0246/b001.png)](../../scans/p0246/b001.png)

Further examples are given by the following brief calculations.

[![Original typesetting, page 221](../scans/reflow-bands/p0246/b002-0.png)](../scans/reflow-bands/p0246/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0246/b002-1.png" alt="Printed notation, page 221" width="507" height="85" style="width:6.084em;height:auto;vertical-align:-0.293em"> This <img class="inline-scan" src="../scans/reflow-bands/p0246/b002-2.png" alt="Printed notation, page 221" width="319" height="66" style="width:3.828em;height:auto;vertical-align:-0.029em"> can be expressed as <img class="inline-scan" src="../scans/reflow-bands/p0246/b002-3.png" alt="Printed notation, page 221" width="554" height="86" style="width:6.648em;height:auto;vertical-align:-0.269em">

[![Original typesetting, page 221](../scans/reflow-bands/p0246/b002-4.png)](../scans/reflow-bands/p0246/b002-4.png)

For <img class="inline-scan" src="../scans/reflow-inline/p0246/i001-2.png" alt="Original inline notation, page 221" width="208" height="70" style="width:2.496em;height:auto;vertical-align:-0.132em"> we obtain from the chain rule that

[![Original typesetting on page 221, passage 3](../../scans/p0246/b003.png)](../../scans/p0246/b003.png)

Hence generally for <img class="inline-scan" src="../../scans/p0246/i002.png" alt="Original inline notation, page 221" width="205" height="68" style="width:2.460em;height:auto;vertical-align:-0.120em">

[![Original typesetting on page 221, passage 4](../../scans/p0246/b004.png)](../../scans/p0246/b004.png)

<img class="inline-scan" src="../../scans/p0246/i003.png" alt="Original inline notation, page 221" width="360" height="76" style="width:4.320em;height:auto;vertical-align:-0.216em"> By definition of <img class="inline-scan" src="../scans/reflow-inline/p0246/i004-1.png" alt="Original inline notation, page 221" width="69" height="84" style="width:0.828em;height:auto;vertical-align:-0.300em"> (see <img class="inline-scan" src="../scans/reflow-inline/p0246/i004-3.png" alt="Original inline notation, page 221" width="242" height="84" style="width:2.904em;height:auto;vertical-align:-0.300em"> we have

[![Original typesetting, page 221](../scans/reflow-bands/p0246/b005-0.png)](../scans/reflow-bands/p0246/b005-0.png)

except for <img class="inline-scan" src="../scans/reflow-bands/p0246/b005-1.png" alt="Printed notation, page 221" width="197" height="54" style="width:2.749em;height:auto;vertical-align:-0.005em">

<a id="page-247"></a>

## Page 222

[Original page](../../scans/p0247.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0247/b001-0.png" alt="Printed notation, page 222" width="554" height="91" style="width:6.454em;height:auto;vertical-align:-0.284em"> Then

[![Original typesetting, page 222](../scans/reflow-bands/p0247/b001-1.png)](../scans/reflow-bands/p0247/b001-1.png)

The same result was obtained already on <img class="inline-scan" src="../scans/p0247/i001.png" alt="Original inline notation, page 222" width="228" height="83" style="width:2.656em;height:auto;vertical-align:-0.291em"> from the rule for the derivative of the inverse function.

[![Original typesetting, page 222](../scans/reflow-bands/p0247/b002-0.png)](../scans/reflow-bands/p0247/b002-0.png)

with <img class="inline-scan" src="../scans/reflow-bands/p0247/b002-1.png" alt="Printed notation, page 222" width="791" height="93" style="width:9.216em;height:auto;vertical-align:-0.296em"> we find

[![Original typesetting, page 222](../scans/reflow-bands/p0247/b002-2.png)](../scans/reflow-bands/p0247/b002-2.png)

For example, when <img class="inline-scan" src="../scans/reflow-bands/p0247/b002-3.png" alt="Printed notation, page 222" width="571" height="87" style="width:6.652em;height:auto;vertical-align:-0.273em"> we have

[![Original typesetting, page 222](../scans/reflow-bands/p0247/b002-4.png)](../scans/reflow-bands/p0247/b002-4.png)

<img class="inline-scan" src="../../scans/p0247/i002.png" alt="Original inline notation, page 222" width="55" height="41" style="width:0.673em;height:auto;vertical-align:0.000em"> *The Generalized Mean Value Theorem*

<i>of the Differential Calculus</i>

As an application of the chain rule we derive the *generalized mean value* *theorem* of differential calculus. Consider two functions <i>F</i>(<i>x</i>) and <i>G</i>(<i>x</i>), continuous on a closed interval <img class="inline-scan" src="../../scans/p0247/i005.png" alt="Original inline notation, page 222" width="163" height="70" style="width:2.081em;height:auto;vertical-align:-0.191em"> of the <img class="inline-scan" src="../scans/p0247/i006.png" alt="Original inline notation, page 222" width="207" height="68" style="width:2.643em;height:auto;vertical-align:-0.166em"> and differentiable on the interior of that interval. We assume that <img class="inline-scan" src="../../scans/p0247/i007.png" alt="Original inline notation, page 222" width="161" height="71" style="width:2.055em;height:auto;vertical-align:-0.179em"> is positive. The ordinary mean value. theorem of differential calculus applied separately to <i>F</i> and <i>G</i>

[![Original typesetting on page 222, passage 3](../../scans/p0247/b003.png)](../../scans/p0247/b003.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0247/i009-2.png" alt="Original inline notation, page 222" width="35" height="67" style="width:0.447em;height:auto;vertical-align:-0.153em"> and <img class="inline-scan" src="../scans/reflow-inline/p0247/i009-4.png" alt="Original inline notation, page 222" width="37" height="67" style="width:0.472em;height:auto;vertical-align:-0.153em"> are suitable intermediate values in the open interval <img class="inline-scan" src="../../scans/p0247/i010.png" alt="Original inline notation, page 222" width="184" height="69" style="width:2.349em;height:auto;vertical-align:-0.140em"> The generalized mean value theorem states that we can write the difference quotient in the simpler form

[![Original typesetting on page 222, passage 4](../../scans/p0247/b004.png)](../../scans/p0247/b004.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0247/i011-2.png" alt="Original inline notation, page 222" width="76" height="58" style="width:0.970em;height:auto;vertical-align:-0.051em"> and <img class="inline-scan" src="../scans/reflow-inline/p0247/i011-4.png" alt="Original inline notation, page 222" width="72" height="58" style="width:0.919em;height:auto;vertical-align:-0.051em"> are evaluated at *the same intermediate value* <img class="inline-scan" src="../scans/p0247/i012.png" alt="Original inline notation, page 222" width="46" height="65" style="width:0.587em;height:auto;vertical-align:-0.140em">

For the proof we introduce <img class="inline-scan" src="../../scans/p0247/i013.png" alt="Original inline notation, page 222" width="293" height="72" style="width:3.740em;height:auto;vertical-align:-0.166em"> as an independent variable in <img class="inline-scan" src="../../scans/p0247/i014.png" alt="Original inline notation, page 222" width="64" height="54" style="width:0.817em;height:auto;vertical-align:0.013em"> From the assumption <img class="inline-scan" src="../scans/reflow-inline/p0247/i015-2.png" alt="Original printed text, page 222" width="226" height="78" style="width:2.885em;height:auto;vertical-align:-0.281em"> we conclude that the function <img class="inline-scan" src="../scans/reflow-inline/p0247/i017-2.png" alt="Original printed text, page 222" width="292" height="71" style="width:3.728em;height:auto;vertical-align:-0.115em"> is monotonic in the interval <img class="inline-scan" src="../../scans/p0247/i018.png" alt="Original inline notation, page 222" width="177" height="68" style="width:2.260em;height:auto;vertical-align:-0.166em"> and hence that it has an inverse <img class="inline-scan" src="../../scans/p0247/i019.png" alt="Original inline notation, page 222" width="281" height="79" style="width:3.587em;height:auto;vertical-align:-0.255em"> defined in the interval <img class="inline-scan" src="../scans/reflow-bands/p0247/b005-0.png" alt="Printed notation, page 222" width="177" height="70" style="width:2.260em;height:auto;vertical-align:-0.170em"> where <img class="inline-scan" src="../scans/reflow-bands/p0247/b005-1.png" alt="Printed notation, page 222" width="668" height="76" style="width:8.528em;height:auto;vertical-align:-0.196em"> The compound

<a id="page-248"></a>

## Page 223

[Original page](../../scans/p0248.png)

[![Original typesetting on page 223, passage 1](../../scans/p0248/b001.png)](../../scans/p0248/b001.png)

the ordinary mean value theorem we find that

[![Original typesetting, page 223](../scans/reflow-bands/p0248/b002-0.png)](../scans/reflow-bands/p0248/b002-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0248/b002-1.png" alt="Printed notation, page 223" width="41" height="52" style="width:0.479em;height:auto;vertical-align:-0.168em"> is a suitable value between <img class="inline-scan" src="../scans/reflow-bands/p0248/b002-2.png" alt="Printed notation, page 223" width="283" height="72" style="width:3.305em;height:auto;vertical-align:-0.168em"> By the chain rule, we infer

[![Original typesetting, page 223](../scans/reflow-bands/p0248/b002-3.png)](../scans/reflow-bands/p0248/b002-3.png)

To the value <img class="inline-scan" src="../scans/reflow-bands/p0248/b002-4.png" alt="Printed notation, page 223" width="192" height="52" style="width:2.237em;height:auto;vertical-align:-0.156em"> there corresponds a value <img class="inline-scan" src="../scans/reflow-bands/p0248/b002-5.png" alt="Printed notation, page 223" width="429" height="84" style="width:4.998em;height:auto;vertical-align:-0.273em"> in the interval

[![Original typesetting, page 223](../scans/reflow-bands/p0248/b002-6.png)](../scans/reflow-bands/p0248/b002-6.png)

follows.

### 3.4 Some Applications of the Exponential Function {#chapter-03-s5}

Some miscellaneous problems involving the exponential function will illustrate the fundamental importance of this function in all sorts of

[![Original typesetting on page 223, passage 3](../../scans/p0248/b003.png)](../../scans/p0248/b003.png)

<img class="inline-scan" src="../../scans/p0248/i001.png" alt="Original inline notation, page 223" width="62" height="43" style="width:0.775em;height:auto;vertical-align:-0.038em"> ***Definition of the Exponential Function***

***by Means of*** <img class="inline-scan" src="../../scans/p0248/i002.png" alt="Original inline notation, page 223" width="42" height="41" style="width:0.525em;height:auto;vertical-align:-0.025em"> ***Differential Equation***

We can define the exponential function by a simple property, whose use obviates many detailed arguments in particular cases.

[![Original typesetting on page 223, passage 4](../../scans/p0248/b004.png)](../../scans/p0248/b004.png)

*satisfies the equation* <img class="inline-scan" src="../../scans/p0248/i003.png" alt="Original inline notation, page 223" width="296" height="81" style="width:3.662em;height:auto;vertical-align:-0.198em">

Since <img class="inline-scan" src="../scans/reflow-bands/p0248/b005-0.png" alt="Printed notation, page 223" width="251" height="89" style="width:2.924em;height:auto;vertical-align:-0.284em"> expresses a relation between the function and its derivative, it is called the <em>differential equation</em> of the exponential function.

It is clear that <img class="inline-scan" src="../scans/reflow-inline/p0248/i004-2.png" alt="Original printed text, page 223" width="300" height="85" style="width:3.495em;height:auto;vertical-align:-0.186em"> satisfies this equation for any arbitrary constant <img class="inline-scan" src="../scans/reflow-bands/p0248/b006-0.png" alt="Printed notation, page 223" width="56" height="46" style="width:0.652em;height:auto;vertical-align:-0.040em"> Conversely, no other function satisfies the differential

[![Original typesetting, page 223](../scans/reflow-bands/p0248/b006-1.png)](../scans/reflow-bands/p0248/b006-1.png)

function <img class="inline-scan" src="../scans/reflow-bands/p0248/b006-2.png" alt="Printed notation, page 223" width="362" height="91" style="width:4.217em;height:auto;vertical-align:-0.202em"> We then have

[![Original typesetting, page 223](../scans/reflow-bands/p0248/b006-3.png)](../scans/reflow-bands/p0248/b006-3.png)

However, the right-hand side vanishes, since we have assumed that <img class="inline-scan" src="../scans/reflow-bands/p0248/b007-0.png" alt="Printed notation, page 223" width="306" height="83" style="width:3.565em;height:auto;vertical-align:-0.190em"> hence <img class="inline-scan" src="../scans/reflow-bands/p0248/b007-1.png" alt="Printed notation, page 223" width="252" height="80" style="width:2.936em;height:auto;vertical-align:-0.155em"> so that by <img class="inline-scan" src="../scans/reflow-bands/p0248/b007-2.png" alt="Printed notation, page 223" width="302" height="85" style="width:3.518em;height:auto;vertical-align:-0.272em"> is a constant <img class="inline-scan" src="../scans/reflow-bands/p0248/b007-3.png" alt="Printed notation, page 223" width="370" height="79" style="width:4.311em;height:auto;vertical-align:-0.167em"> <img class="inline-scan" src="../../scans/p0248/i007.png" alt="Original inline notation, page 223" width="129" height="59" style="width:1.503em;height:auto;vertical-align:-0.023em"> as we wished to prove.

We shall now apply this theorem to a number of examples.

<a id="page-249"></a>

## Page 224

[Original page](../../scans/p0249.png)

[![Original typesetting on page 224, passage 1](../../scans/p0249/b001.png)](../../scans/p0249/b001.png)

*Radioactive Disintegration*

A capital sum, or principal, augmented by its interest at regular periods of time, increases by jumps at these interest periods in the following manner. If <img class="inline-scan" src="../scans/p0249/i001.png" alt="Original inline notation, page 224" width="158" height="61" style="width:1.841em;height:auto;vertical-align:-0.023em"> is the percent of interest, and furthermore, if the interest accrued is added to the principal at the end of each year, after <img class="inline-scan" src="../../scans/p0249/i002.png" alt="Original inline notation, page 224" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> years the accumulated amount of an original principal of <img class="inline-scan" src="../../scans/p0249/i003.png" alt="Original inline notation, page 224" width="24" height="61" style="width:0.280em;height:auto;vertical-align:-0.047em">

[![Original typesetting on page 224, passage 2](../../scans/p0249/b002.png)](../../scans/p0249/b002.png)

If, however, the principal had the interest added to it not at the end of each year, but at the end of each <img class="inline-scan" src="../../scans/p0249/i004.png" alt="Original inline notation, page 224" width="114" height="61" style="width:1.328em;height:auto;vertical-align:0.000em"> part of a year, after <img class="inline-scan" src="../../scans/p0249/i005.png" alt="Original inline notation, page 224" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.012em"> years the principal would amount to

[![Original typesetting on page 224, passage 3](../../scans/p0249/b003.png)](../../scans/p0249/b003.png)

Taking <img class="inline-scan" src="../scans/reflow-inline/p0249/i006-2.png" alt="Original inline notation, page 224" width="200" height="83" style="width:2.330em;height:auto;vertical-align:-0.245em"> for the sake of simplicity, we find that the principal 1 has increased after one year to

[![Original typesetting on page 224, passage 4](../../scans/p0249/b004.png)](../../scans/p0249/b004.png)

If we now let <img class="inline-scan" src="../../scans/p0249/i008.png" alt="Original inline notation, page 224" width="38" height="40" style="width:0.443em;height:auto;vertical-align:-0.023em"> increase beyond all bounds, that is, if we let the interest be credited at shorter and shorter intervals, the limiting case will mean in a sense that the compound interest is credited at each instant; then the total amount after one year will be <img class="inline-scan" src="../../scans/p0249/i009.png" alt="Original inline notation, page 224" width="63" height="55" style="width:0.734em;height:auto;vertical-align:-0.023em"> times the original principal (see <img class="inline-scan" src="../scans/reflow-inline/p0249/i010-2.png" alt="Original inline notation, page 224" width="268" height="86" style="width:3.123em;height:auto;vertical-align:-0.280em"> Similarly, if the interest is calculated in this manner, an original principal of <img class="inline-scan" src="../../scans/p0249/i011.png" alt="Original inline notation, page 224" width="22" height="59" style="width:0.256em;height:auto;vertical-align:-0.012em"> will have grown after <img class="inline-scan" src="../../scans/p0249/i012.png" alt="Original inline notation, page 224" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> years to an amount <img class="inline-scan" src="../scans/reflow-inline/p0249/i013-1.png" alt="Original inline notation, page 224" width="122" height="73" style="width:1.421em;height:auto;vertical-align:-0.151em"> here <i>x</i> may be any number, integral or otherwise,

The discussion in Section <img class="inline-scan" src="../../scans/p0249/i014.png" alt="Original inline notation, page 224" width="143" height="62" style="width:1.666em;height:auto;vertical-align:-0.035em"> forms a framework into which examples of this type are readily fitted. We consider a quantity, given by the number <i>y</i>, which increases (or decreases) with time so that the rate at which this quantity increases or decreases is proportional to the total quantity. Then with time as the independent variable <img class="inline-scan" src="../../scans/p0249/i016.png" alt="Original inline notation, page 224" width="62" height="54" style="width:0.722em;height:auto;vertical-align:-0.163em"> we obtain a law of the form <img class="inline-scan" src="../../scans/p0249/i017.png" alt="Original inline notation, page 224" width="274" height="80" style="width:3.192em;height:auto;vertical-align:-0.186em"> for the rate of increase, where <img class="inline-scan" src="../../scans/p0249/i018.png" alt="Original inline notation, page 224" width="61" height="51" style="width:0.711em;height:auto;vertical-align:-0.151em"> the factor of proportionality, is positive or negative depending on whether the quantity is increasing or decreasing. Then in accordance with Section <img class="inline-scan" src="../../scans/p0249/i019.png" alt="Original inline notation, page 224" width="145" height="62" style="width:1.689em;height:auto;vertical-align:-0.012em"> the quantity <img class="inline-scan" src="../../scans/p0249/i020.png" alt="Original inline notation, page 224" width="41" height="57" style="width:0.478em;height:auto;vertical-align:-0.175em"> itself is represented by a formula

[![Original typesetting on page 224, passage 5](../../scans/p0249/b005.png)](../../scans/p0249/b005.png)

where the meaning of the constant <img class="inline-scan" src="../../scans/p0249/i021.png" alt="Original inline notation, page 224" width="34" height="41" style="width:0.396em;height:auto;vertical-align:-0.012em"> is immediately obvious if we consider the instant <img class="inline-scan" src="../scans/reflow-inline/p0249/i023-2.png" alt="Original printed text, page 224" width="224" height="64" style="width:2.610em;height:auto;vertical-align:-0.023em"> At that instant <img class="inline-scan" src="../scans/reflow-inline/p0249/i024-2.png" alt="Original printed text, page 224" width="278" height="76" style="width:3.239em;height:auto;vertical-align:-0.163em"> and we find that

<a id="page-250"></a>

## Page 225

[Original page](../../scans/p0250.png)

<img class="inline-scan" src="../scans/reflow-bands/p0250/b001-0.png" alt="Printed notation, page 225" width="233" height="60" style="width:2.768em;height:auto;vertical-align:-0.218em"> is the quantity at the beginning of the time considered, so that we may write

[![Original typesetting on page 225, passage 2](../../scans/p0250/b002.png)](../../scans/p0250/b002.png)

A characteristic example is that of *radioactive disintegration.* The rate at which the total quantity <img class="inline-scan" src="../../scans/p0250/i001.png" alt="Original inline notation, page 225" width="42" height="57" style="width:0.499em;height:auto;vertical-align:-0.190em"> of the radioactive substance is diminishing is proportional at any instant to the total quantity present at that instant; this is a <img class="inline-scan" src="../scans/p0250/i002.png" alt="Original inline notation, page 225" width="196" height="83" style="width:2.329em;height:auto;vertical-align:-0.273em"> plausible, for each portion of the substance decreases as rapidly as every other portion. Therefore the quantity <i>y</i> of the substance expressed as a function of time satisfies a relation of the form <img class="inline-scan" src="../scans/reflow-inline/p0250/i004-1.png" alt="Original inline notation, page 225" width="376" height="79" style="width:4.467em;height:auto;vertical-align:-0.178em"> where <i>k</i> is to be taken as positive since we are dealing with a diminishing quantity. The quantity of substance is thus expressed as a function of the time by <img class="inline-scan" src="../scans/reflow-inline/p0250/i007-2.png" alt="Original printed text, page 225" width="389" height="88" style="width:4.622em;height:auto;vertical-align:-0.261em"> where <img class="inline-scan" src="../scans/reflow-inline/p0250/i008-2.png" alt="Original printed text, page 225" width="70" height="77" style="width:0.832em;height:auto;vertical-align:-0.190em"> is the amount of the substance at the beginning of the time considered

[![Original typesetting, page 225](../scans/reflow-bands/p0250/b003-0.png)](../scans/reflow-bands/p0250/b003-0.png)

After a certain time <img class="inline-scan" src="../scans/reflow-bands/p0250/b003-1.png" alt="Printed notation, page 225" width="42" height="37" style="width:0.499em;height:auto;vertical-align:-0.005em"> the radioactive substance will have diminished to half its original quantity. This so-called *half-life* is given by the equation

[![Original typesetting on page 225, passage 4](../../scans/p0250/b004.png)](../../scans/p0250/b004.png)

<img class="inline-scan" src="../../scans/p0250/i009.png" alt="Original inline notation, page 225" width="55" height="42" style="width:0.660em;height:auto;vertical-align:-0.036em"> *Cooling or Heating of* <img class="inline-scan" src="../../scans/p0250/i010.png" alt="Original inline notation, page 225" width="42" height="41" style="width:0.504em;height:auto;vertical-align:-0.012em"> *Body by* <img class="inline-scan" src="../../scans/p0250/i011.png" alt="Original inline notation, page 225" width="42" height="41" style="width:0.504em;height:auto;vertical-align:0.000em"> *Surrounding Medium*

Another typical example of the occurrence of the exponential function is the cooling of a body, for example, a metal plate of uniform temperature which is immersed in a very large bath of lower temperature. We assume that the surrounding bath is so large that its temperature is unaffected by the cooling process. We further assume that at each instant all parts of the immersed body are at the same temperature, and that the rate at which the temperature changes is proportional to the difference of the temperature <img class="inline-scan" src="../scans/p0250/i012.png" alt="Original inline notation, page 225" width="195" height="63" style="width:2.317em;height:auto;vertical-align:-0.024em"> body and that of the surrounding medium (Newton's law of cooling).

If we denote the time by <img class="inline-scan" src="../../scans/p0250/i013.png" alt="Original inline notation, page 225" width="40" height="39" style="width:0.475em;height:auto;vertical-align:0.000em"> and the temperature difference between the body and the bath by <img class="inline-scan" src="../scans/reflow-bands/p0250/b005-0.png" alt="Printed notation, page 225" width="323" height="82" style="width:3.838em;height:auto;vertical-align:-0.243em"> this law of cooling is expressed by the equation

[![Original typesetting on page 225, passage 6](../../scans/p0250/b006.png)](../../scans/p0250/b006.png)

where <i>k</i> is a positive constant (whose value is a physical characteristic of the substance of the body). From this differential equation, which expresses the effect of the cooling process at a given instant, we obtain by means <img class="inline-scan" src="../scans/p0250/i015.png" alt="Original inline notation, page 225" width="603" height="95" style="width:7.164em;height:auto;vertical-align:-0.285em"> an "integral law" giving us the temperature at any arbitrary time <img class="inline-scan" src="../../scans/p0250/i016.png" alt="Original inline notation, page 225" width="42" height="38" style="width:0.499em;height:auto;vertical-align:0.024em"> in the form

[![Original typesetting on page 225, passage 7](../../scans/p0250/b007.png)](../../scans/p0250/b007.png)

<a id="page-251"></a>

## Page 226

[Original page](../../scans/p0251.png)

[![Original typesetting on page 226, passage 1](../../scans/p0251/b001.png)](../../scans/p0251/b001.png)

This shows that the temperature decreases "exponentially" and tends to become equal to the external temperature. The rapidity with which this happens is expressed by the number <img class="inline-scan" src="../../scans/p0251/i001.png" alt="Original inline notation, page 226" width="65" height="64" style="width:0.757em;height:auto;vertical-align:-0.023em"> As before, the meaning of the constant <img class="inline-scan" src="../../scans/p0251/i002.png" alt="Original inline notation, page 226" width="34" height="42" style="width:0.396em;height:auto;vertical-align:0.012em"> is that of the initial temperature at the instant <img class="inline-scan" src="../../scans/p0251/i003.png" alt="Original inline notation, page 226" width="228" height="75" style="width:2.656em;height:auto;vertical-align:-0.198em"> <img class="inline-scan" src="../scans/reflow-bands/p0251/b002-0.png" alt="Printed notation, page 226" width="254" height="61" style="width:2.959em;height:auto;vertical-align:-0.179em"> so that our law of cooling can be written in the form

[![Original typesetting, page 226](../scans/reflow-bands/p0251/b002-1.png)](../scans/reflow-bands/p0251/b002-1.png)

Obviously, the same discussion applies also to the heating of a body. The only difference is that the initial difference of temperature <img class="inline-scan" src="../scans/reflow-inline/p0251/i004-1.png" alt="Original inline notation, page 226" width="70" height="78" style="width:0.816em;height:auto;vertical-align:-0.221em"> is in this case negative instead of positive.

<img class="inline-scan" src="../../scans/p0251/i005.png" alt="Original inline notation, page 226" width="61" height="62" style="width:0.739em;height:auto;vertical-align:-0.036em"> *Variation of the Atmospheric Pressure with*

*the Height above the Surface of the Earth*

[![Original typesetting on page 226, passage 3](../../scans/p0251/b003.png)](../../scans/p0251/b003.png)

A further example of the occurrence of the exponential formula is in the variation of atmospheric pressure with height: We make use of <img class="inline-scan" src="../../scans/p0251/i006.png" alt="Original inline notation, page 226" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.198em"> the physical fact that the atmospheric pressure is equal to the weight of the column of air vertically above a surface of area one, and (2) of Boyle's law, according to which the pressure <img class="inline-scan" src="../../scans/p0251/i008.png" alt="Original inline notation, page 226" width="51" height="63" style="width:0.594em;height:auto;vertical-align:-0.245em"> of the air at a given constant temperature is proportional to the density <img class="inline-scan" src="../scans/reflow-bands/p0251/b004-0.png" alt="Printed notation, page 226" width="45" height="44" style="width:0.524em;height:auto;vertical-align:-0.016em"> of the air. <img class="inline-scan" src="../scans/reflow-bands/p0251/b004-1.png" alt="Printed notation, page 226" width="283" height="86" style="width:3.297em;height:auto;vertical-align:-0.284em"> law, expressed in symbols, is <img class="inline-scan" src="../scans/reflow-inline/p0251/i009-1.png" alt="Original inline notation, page 226" width="282" height="82" style="width:3.285em;height:auto;vertical-align:-0.268em"> where <i>a</i> is a constant depending on a specific physical property of the air. Our problem is to determine <img class="inline-scan" src="../../scans/p0251/i010.png" alt="Original inline notation, page 226" width="312" height="84" style="width:3.635em;height:auto;vertical-align:-0.268em"> as a function of the height <img class="inline-scan" src="../../scans/p0251/i011.png" alt="Original inline notation, page 226" width="52" height="63" style="width:0.606em;height:auto;vertical-align:-0.012em"> above the surface of the earth.

If by <img class="inline-scan" src="../scans/reflow-inline/p0251/i012-2.png" alt="Original inline notation, page 226" width="82" height="85" style="width:0.955em;height:auto;vertical-align:-0.291em"> we denote the atmospheric pressure at the surface of the earth, that is, the total weight of the air column supported by a unit area, by <img class="inline-scan" src="../../scans/p0251/i013.png" alt="Original inline notation, page 226" width="47" height="63" style="width:0.548em;height:auto;vertical-align:-0.291em"> the gravitational constant, and by <img class="inline-scan" src="../../scans/p0251/i014.png" alt="Original inline notation, page 226" width="137" height="79" style="width:1.596em;height:auto;vertical-align:-0.198em"> the density of the air at the height <img class="inline-scan" src="../scans/reflow-bands/p0251/b005-0.png" alt="Printed notation, page 226" width="40" height="65" style="width:0.466em;height:auto;vertical-align:-0.028em"> above the earth, the <img class="inline-scan" src="../scans/reflow-bands/p0251/b005-1.png" alt="Printed notation, page 226" width="257" height="88" style="width:2.994em;height:auto;vertical-align:-0.261em"> of the column up to the

[![Original typesetting, page 226](../scans/reflow-bands/p0251/b005-2.png)](../scans/reflow-bands/p0251/b005-2.png)

By differentiation this yields the following relation between the pressure <img class="inline-scan" src="../scans/reflow-bands/p0251/b006-0.png" alt="Printed notation, page 226" width="314" height="90" style="width:3.658em;height:auto;vertical-align:-0.318em"> and the density <img class="inline-scan" src="../scans/reflow-bands/p0251/b006-1.png" alt="Printed notation, page 226" width="167" height="82" style="width:1.946em;height:auto;vertical-align:-0.237em">

[![Original typesetting, page 226](../scans/reflow-bands/p0251/b006-2.png)](../scans/reflow-bands/p0251/b006-2.png)

We now use Boyle's law to eliminate the quantity <img class="inline-scan" src="../../scans/p0251/i015.png" alt="Original inline notation, page 226" width="42" height="43" style="width:0.489em;height:auto;vertical-align:0.023em"> from this equation, thus obtaining an equation <img class="inline-scan" src="../../scans/p0251/i016.png" alt="Original inline notation, page 226" width="489" height="88" style="width:5.697em;height:auto;vertical-align:-0.256em"> which involves the unknown pressure function only. From <img class="inline-scan" src="../scans/reflow-bands/p0251/b007-0.png" alt="Printed notation, page 226" width="505" height="87" style="width:5.884em;height:auto;vertical-align:-0.272em"> it follows that

[![Original typesetting, page 226](../scans/reflow-bands/p0251/b007-1.png)](../scans/reflow-bands/p0251/b007-1.png)

<img class="inline-scan" src="../../scans/p0251/i017.png" alt="Original inline notation, page 226" width="198" height="77" style="width:2.700em;height:auto;vertical-align:-0.300em"> is the weight of the air per unit volume at the height <img class="inline-scan" src="../../scans/p0251/i018.png" alt="Original inline notation, page 226" width="49" height="56" style="width:0.668em;height:auto;vertical-align:0.014em">

<a id="page-252"></a>

## Page 227

[Original page](../../scans/p0252.png)

If as above we denote the pressure <img class="inline-scan" src="../../scans/p0252/i001.png" alt="Original inline notation, page 227" width="153" height="84" style="width:1.783em;height:auto;vertical-align:-0.245em"> at the earth's surface by <img class="inline-scan" src="../scans/reflow-inline/p0252/i002-1.png" alt="Original inline notation, page 227" width="97" height="83" style="width:1.130em;height:auto;vertical-align:-0.268em"> it follows immediately that <img class="inline-scan" src="../scans/reflow-inline/p0252/i004-2.png" alt="Original printed text, page 227" width="248" height="85" style="width:2.889em;height:auto;vertical-align:-0.280em"> and consequently

[![Original typesetting on page 227, passage 1](../../scans/p0252/b001.png)](../../scans/p0252/b001.png)

Taking the logarithms yields

[![Original typesetting on page 227, passage 2](../../scans/p0252/b002.png)](../../scans/p0252/b002.png)

These two formulas are applied frequently. For example, if the constant <i>a</i> is known, they enable us to find the height of a place from the baro- metric pressure or to find the difference in height of two places by measuring the atmospheric pressure at each place. Again, if the atmospheric pressure and the height <img class="inline-scan" src="../../scans/p0252/i009.png" alt="Original inline notation, page 227" width="39" height="63" style="width:0.454em;height:auto;vertical-align:-0.012em"> are known, we can determine the constant <i>a</i>, which is of great importance in gas theory.

<img class="inline-scan" src="../../scans/p0252/i011.png" alt="Original inline notation, page 227" width="56" height="40" style="width:0.679em;height:auto;vertical-align:-0.024em"> *Progress of* <img class="inline-scan" src="../../scans/p0252/i012.png" alt="Original inline notation, page 227" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.012em"> *Chemical Reaction*

We now consider an example from chemistry, the so-called <i>uni-</i> *molecular reaction.* We suppose that a substance is dissolved in a large amount of solvent, say a quantity of cane sugar in water. If a chemical reaction occurs, the chemical law of mass action in this case states that the rate of reaction is proportional to the quantity of reacting substance present. We suppose that the cane sugar is being transformed by catalytic action into invert sugar, and we denote by <img class="inline-scan" src="../../scans/p0252/i014.png" alt="Original inline notation, page 227" width="135" height="78" style="width:1.573em;height:auto;vertical-align:-0.221em"> the quantity of cane sugar which at time <img class="inline-scan" src="../../scans/p0252/i015.png" alt="Original inline notation, page 227" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> is still unchanged. The velocity of reaction is then <img class="inline-scan" src="../../scans/p0252/i016.png" alt="Original inline notation, page 227" width="282" height="83" style="width:3.285em;height:auto;vertical-align:-0.221em"> and in accordance with the law of mass action an equation of the form

[![Original typesetting on page 227, passage 3](../../scans/p0252/b003.png)](../../scans/p0252/b003.png)

holds, where <img class="inline-scan" src="../../scans/p0252/i017.png" alt="Original inline notation, page 227" width="45" height="63" style="width:0.524em;height:auto;vertical-align:-0.012em"> is a constant depending on the substance reacting. From this instantaneous or differential law we immediately obtain, as <img class="inline-scan" src="../scans/p0252/i018.png" alt="Original inline notation, page 227" width="343" height="83" style="width:3.996em;height:auto;vertical-align:-0.280em"> an integral law, <img class="inline-scan" src="../scans/p0252/i019.png" alt="Original inline notation, page 227" width="218" height="62" style="width:2.540em;height:auto;vertical-align:-0.023em"> gives us the amount of cane sugar as a function of the time:

[![Original typesetting on page 227, passage 4](../../scans/p0252/b004.png)](../../scans/p0252/b004.png)

This formula shows us clearly how the chemical reaction tends asymptotically to its final state <img class="inline-scan" src="../scans/reflow-inline/p0252/i021-2.png" alt="Original printed text, page 227" width="227" height="76" style="width:2.645em;height:auto;vertical-align:-0.163em"> that is, complete transformation of the reacting substance. The constant <img class="inline-scan" src="../../scans/p0252/i024.png" alt="Original inline notation, page 227" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.035em"> is obviously the quantity of cane sugar present at time <img class="inline-scan" src="../../scans/p0252/i025.png" alt="Original inline notation, page 227" width="228" height="61" style="width:2.656em;height:auto;vertical-align:0.000em">

<a id="page-253"></a>

## Page 228

[Original page](../../scans/p0253.png)

<img class="inline-scan" src="../../scans/p0253/i001.png" alt="Original inline notation, page 228" width="65" height="77" style="width:0.780em;height:auto;vertical-align:-0.192em"> *Switching an Electric Circuit On* <i>or Off</i>

As a final example we consider the growth of a direct electric current when a circuit is completed, or its decay when the circuit is broken. If <i>R</i> is the resistance of the circuit and <img class="inline-scan" src="../../scans/p0253/i004.png" alt="Original inline notation, page 228" width="57" height="59" style="width:0.684em;height:auto;vertical-align:-0.012em"> the electromotive force (volt- age), the current <i>I</i> gradually increases from its original value zero to the steady final value <img class="inline-scan" src="../../scans/p0253/i008.png" alt="Original inline notation, page 228" width="156" height="79" style="width:1.872em;height:auto;vertical-align:-0.204em"> We have therefore to consider <img class="inline-scan" src="../scans/p0253/i009.png" alt="Original inline notation, page 228" width="213" height="60" style="width:2.556em;height:auto;vertical-align:-0.060em"> function of the time <img class="inline-scan" src="../../scans/p0253/i010.png" alt="Original inline notation, page 228" width="59" height="41" style="width:0.708em;height:auto;vertical-align:-0.012em"> The growth of the current depends on the self- induction of the circuit; the circuit has a characteristic constant <img class="inline-scan" src="../../scans/p0253/i011.png" alt="Original inline notation, page 228" width="75" height="71" style="width:0.900em;height:auto;vertical-align:-0.204em"> the *coefficient of self-induction,* of such a nature that, as the current increases, an electromotive force of magnitude <img class="inline-scan" src="../scans/reflow-bands/p0253/b001-0.png" alt="Printed notation, page 228" width="278" height="85" style="width:3.336em;height:auto;vertical-align:-0.269em"> opposed to the external electromotive force <img class="inline-scan" src="../../scans/p0253/i012.png" alt="Original inline notation, page 228" width="71" height="70" style="width:0.852em;height:auto;vertical-align:-0.144em"> is developed. From Ohm's law, asserting that the product of the resistance and the current is at each instant equal to the actual effective voltage, we obtain the relation

[![Original typesetting, page 228](../scans/reflow-bands/p0253/b002-0.png)](../scans/reflow-bands/p0253/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0253/b002-1.png" alt="Printed notation, page 228" width="651" height="98" style="width:7.812em;height:auto;vertical-align:-0.316em"> Recalling <img class="inline-scan" src="../scans/reflow-bands/p0253/b002-2.png" alt="Printed notation, page 228" width="316" height="80" style="width:3.792em;height:auto;vertical-align:-0.220em"> we find <img class="inline-scan" src="../scans/reflow-bands/p0253/b002-3.png" alt="Printed notation, page 228" width="529" height="88" style="width:6.348em;height:auto;vertical-align:-0.304em"> thus we obtain the expression

[![Original typesetting on page 228, passage 3](../../scans/p0253/b003.png)](../../scans/p0253/b003.png)

for the current as a function of the time.

This expression shows how the current tends asymptotically to its steady value <img class="inline-scan" src="../../scans/p0253/i013.png" alt="Original inline notation, page 228" width="138" height="82" style="width:1.656em;height:auto;vertical-align:-0.204em"> when the circuit is closed.

### 3.5 The Hyperbolic Functions {#chapter-03-s6}

[![Original typesetting on page 228, passage 4](../../scans/p0253/b004.png)](../../scans/p0253/b004.png)

In many applications the exponential function enters in combinations

[![Original typesetting on page 228, passage 5](../../scans/p0253/b005.png)](../../scans/p0253/b005.png)

It is convenient to introduce these and similar combinations as special functions; we denote them as follows:

[![Original typesetting on page 228, passage 6](../../scans/p0253/b006.png)](../../scans/p0253/b006.png)

<a id="page-254"></a>

## Page 229

[Original page](../../scans/p0254.png)

[![Figure 3.9](../scans/reflow-figures/0254-001-01.png)](../scans/reflow-figures/0254-001-01.png)

**Figure 3.9**

and we call them the *hyperbolic sine, hyperbolic cosine, hyperbolic* *tangent,* and *hyperbolic cotangent* respectively. The functions <img class="inline-scan" src="../../scans/p0254/i001.png" alt="Original inline notation, page 229" width="226" height="75" style="width:2.685em;height:auto;vertical-align:-0.178em"> <img class="inline-scan" src="../scans/reflow-inline/p0254/i002-1.png" alt="Original inline notation, page 229" width="241" height="75" style="width:2.863em;height:auto;vertical-align:-0.166em"> and <img class="inline-scan" src="../scans/reflow-inline/p0254/i002-3.png" alt="Original inline notation, page 229" width="222" height="75" style="width:2.638em;height:auto;vertical-align:-0.166em"> are defined for all values of <img class="inline-scan" src="../../scans/p0254/i003.png" alt="Original inline notation, page 229" width="61" height="55" style="width:0.725em;height:auto;vertical-align:-0.190em"> whereas for coth <i>x</i> the point <img class="inline-scan" src="../scans/reflow-inline/p0254/i005-2.png" alt="Original inline notation, page 229" width="191" height="85" style="width:2.269em;height:auto;vertical-align:-0.285em"> must be excluded. The names are chosen to express a certain analogy with the trigonometric functions; it is this analogy, which we are about to study in detail, that justifies special consideration of our new functions. In Figs. <img class="inline-scan" src="../scans/reflow-inline/p0254/i006-1.png" alt="Original inline notation, page 229" width="309" height="76" style="width:3.671em;height:auto;vertical-align:-0.154em"> and <img class="inline-scan" src="../scans/reflow-inline/p0254/i006-3.png" alt="Original inline notation, page 229" width="134" height="76" style="width:1.592em;height:auto;vertical-align:-0.154em"> the graphs of the hyperbolic functions are shown; the dotted lines in Fig. <img class="inline-scan" src="../../scans/p0254/i007.png" alt="Original inline notation, page 229" width="100" height="62" style="width:1.188em;height:auto;vertical-align:0.000em"> are the graphs of <img class="inline-scan" src="../scans/reflow-inline/p0254/i008-1.png" alt="Original printed text, page 229" width="329" height="80" style="width:3.909em;height:auto;vertical-align:-0.202em"> and <img class="inline-scan" src="../scans/reflow-inline/p0254/i008-3.png" alt="Original printed text, page 229" width="388" height="80" style="width:4.610em;height:auto;vertical-align:-0.202em"> from which the graphs of <img class="inline-scan" src="../scans/reflow-inline/p0254/i010-2.png" alt="Original printed text, page 229" width="206" height="63" style="width:2.448em;height:auto;vertical-align:-0.024em"> and <img class="inline-scan" src="../scans/reflow-inline/p0254/i010-4.png" alt="Original printed text, page 229" width="223" height="63" style="width:2.650em;height:auto;vertical-align:-0.024em">

[![Original typesetting on page 229, passage 2](../scans/p0254/b002.png)](../scans/p0254/b002.png)

<img class="inline-scan" src="../../scans/p0254/i011.png" alt="Original inline notation, page 229" width="243" height="64" style="width:2.887em;height:auto;vertical-align:-0.024em"> obviously is an <img class="inline-scan" src="../../scans/p0254/i012.png" alt="Original inline notation, page 229" width="468" height="78" style="width:5.560em;height:auto;vertical-align:-0.202em"> that is, a function which remains unchanged when <img class="inline-scan" src="../../scans/p0254/i013.png" alt="Original inline notation, page 229" width="42" height="40" style="width:0.499em;height:auto;vertical-align:0.024em"> is replaced by <img class="inline-scan" src="../scans/reflow-inline/p0254/i014-1.png" alt="Original inline notation, page 229" width="131" height="73" style="width:1.556em;height:auto;vertical-align:-0.143em"> whereas <img class="inline-scan" src="../scans/reflow-inline/p0254/i014-3.png" alt="Original inline notation, page 229" width="205" height="73" style="width:2.436em;height:auto;vertical-align:-0.143em"> is an *odd junction,* that is, a function that changes sign when <img class="inline-scan" src="../../scans/p0254/i015.png" alt="Original inline notation, page 229" width="42" height="39" style="width:0.499em;height:auto;vertical-align:0.036em"> is replaced by <img class="inline-scan" src="../../scans/p0254/i016.png" alt="Original inline notation, page 229" width="252" height="80" style="width:2.994em;height:auto;vertical-align:-0.202em">

[![Original typesetting on page 229, passage 3](../../scans/p0254/b003.png)](../../scans/p0254/b003.png)

<a id="page-255"></a>

## Page 230

[Original page](../../scans/p0255.png)

[![Figure 3.10](../scans/reflow-figures/0255-001-01.png)](../scans/reflow-figures/0255-001-01.png)

**Figure 3.10**

[![Figure 3.11](../scans/reflow-figures/0255-001-02.png)](../scans/reflow-figures/0255-001-02.png)

**Figure 3.11**

<a id="page-256"></a>

## Page 231

[Original page](../../scans/p0256.png)

By its definition, the function

[![Original typesetting on page 231, passage 1](../../scans/p0256/b001.png)](../../scans/p0256/b001.png)

is positive and not less than one for all values of <img class="inline-scan" src="../../scans/p0256/i001.png" alt="Original inline notation, page 231" width="59" height="43" style="width:0.708em;height:auto;vertical-align:-0.036em"> It has its least value when <img class="inline-scan" src="../scans/reflow-bands/p0256/b002-0.png" alt="Printed notation, page 231" width="695" height="64" style="width:8.340em;height:auto;vertical-align:-0.040em">

The fundamental relation between <img class="inline-scan" src="../scans/reflow-inline/p0256/i002-1.png" alt="Original inline notation, page 231" width="223" height="64" style="width:2.676em;height:auto;vertical-align:-0.036em"> and <img class="inline-scan" src="../scans/reflow-inline/p0256/i002-3.png" alt="Original inline notation, page 231" width="207" height="64" style="width:2.484em;height:auto;vertical-align:-0.036em">

[![Original typesetting on page 231, passage 3](../../scans/p0256/b003.png)](../../scans/p0256/b003.png)

follows immediately from the definitions. If we now denote the independent variable by <img class="inline-scan" src="../../scans/p0256/i003.png" alt="Original inline notation, page 231" width="24" height="49" style="width:0.288em;height:auto;vertical-align:-0.012em"> instead of <img class="inline-scan" src="../../scans/p0256/i004.png" alt="Original inline notation, page 231" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> and write

[![Original typesetting on page 231, passage 4](../../scans/p0256/b004.png)](../../scans/p0256/b004.png)

we have

[![Original typesetting on page 231, passage 5](../../scans/p0256/b005.png)](../../scans/p0256/b005.png)

<img class="inline-scan" src="../../scans/p0256/i005.png" alt="Original inline notation, page 231" width="229" height="75" style="width:2.748em;height:auto;vertical-align:-0.192em"> and our formulas make it evident that <img class="inline-scan" src="../../scans/p0256/i006.png" alt="Original inline notation, page 231" width="42" height="57" style="width:0.504em;height:auto;vertical-align:-0.192em"> runs through the whole

[![Original typesetting on page 231, passage 6](../../scans/p0256/b006.png)](../../scans/p0256/b006.png)

<img class="inline-scan" src="../scans/reflow-inline/p0256/i007-1.png" alt="Original inline notation, page 231" width="83" height="79" style="width:0.996em;height:auto;vertical-align:-0.192em"> whereas <img class="inline-scan" src="../scans/reflow-inline/p0256/i007-3.png" alt="Original inline notation, page 231" width="104" height="79" style="width:1.248em;height:auto;vertical-align:-0.192em"> tends to zero. We may therefore state more exactly:

[![Original typesetting on page 231, passage 7](../../scans/p0256/b007.png)](../../scans/p0256/b007.png)

<img class="inline-scan" src="../../scans/p0256/i008.png" alt="Original inline notation, page 231" width="60" height="61" style="width:0.750em;height:auto;vertical-align:-0.025em"> ***Addition Theorems and Formulas for Differentiation***

From their definition we obtain the *addition theorems* for the hyperbolic functions:

[![Original typesetting on page 231, passage 8](../../scans/p0256/b008.png)](../../scans/p0256/b008.png)

The proofs are obtained at once if we write

[![Original typesetting on page 231, passage 9](../../scans/p0256/b009.png)](../../scans/p0256/b009.png)

and insert in these equations

[![Original typesetting on page 231, passage 10](../../scans/p0256/b010.png)](../../scans/p0256/b010.png)

Between these formulas and the corresponding trigonometrical formulas there is a striking analogy. The only difference in the addition theorems is one sign in the first formula.

<a id="page-257"></a>

## Page 232

[Original page](../../scans/p0257.png)

A corresponding analogy holds for the differentiation formulas. Remembering that <img class="inline-scan" src="../../scans/p0257/i001.png" alt="Original inline notation, page 232" width="478" height="82" style="width:5.736em;height:auto;vertical-align:-0.252em"> we readily find that

[![Original typesetting on page 232, passage 1](../../scans/p0257/b001.png)](../../scans/p0257/b001.png)

From the first two equations it follows immediately that <img class="inline-scan" src="../../scans/p0257/i002.png" alt="Original inline notation, page 232" width="389" height="74" style="width:4.668em;height:auto;vertical-align:-0.216em"> and <img class="inline-scan" src="../scans/reflow-inline/p0257/i003-2.png" alt="Original inline notation, page 232" width="374" height="77" style="width:4.482em;height:auto;vertical-align:-0.156em"> are solutions of the *differential equation*

[![Original typesetting on page 232, passage 2](../../scans/p0257/b002.png)](../../scans/p0257/b002.png)

which again only differs in sign from the analogous equation satisfied by the trigonometric functions <img class="inline-scan" src="../scans/reflow-bands/p0257/b003-0.png" alt="Printed notation, page 232" width="974" height="87" style="width:11.688em;height:auto;vertical-align:-0.328em">

<img class="inline-scan" src="../../scans/p0257/i004.png" alt="Original inline notation, page 232" width="59" height="41" style="width:0.753em;height:auto;vertical-align:-0.013em"> *The Inverse Hyperbolic Functions*

To the hyperbolic functions <img class="inline-scan" src="../scans/reflow-bands/p0257/b004-0.png" alt="Printed notation, page 232" width="804" height="77" style="width:9.648em;height:auto;vertical-align:-0.209em"> there correspond inverse functions, which we denote! by

[![Original typesetting, page 232](../scans/reflow-bands/p0257/b005-0.png)](../scans/reflow-bands/p0257/b005-0.png)

Since the function <img class="inline-scan" src="../scans/reflow-bands/p0257/b005-1.png" alt="Printed notation, page 232" width="193" height="64" style="width:2.316em;height:auto;vertical-align:-0.041em"> is monotonic <img class="inline-scan" src="../scans/reflow-bands/p0257/b005-2.png" alt="Printed notation, page 232" width="380" height="89" style="width:4.560em;height:auto;vertical-align:-0.317em"> throughout the

[![Original typesetting, page 232](../scans/reflow-bands/p0257/b005-3.png)](../scans/reflow-bands/p0257/b005-3.png)

for all values of <img class="inline-scan" src="../../scans/p0257/i005.png" alt="Original inline notation, page 232" width="69" height="58" style="width:0.828em;height:auto;vertical-align:-0.192em"> on the other hand, a glance at the graph (see Fig. <img class="inline-scan" src="../scans/reflow-bands/p0257/b006-0.png" alt="Printed notation, page 232" width="398" height="86" style="width:4.776em;height:auto;vertical-align:-0.292em"> shows that <img class="inline-scan" src="../scans/reflow-bands/p0257/b006-1.png" alt="Printed notation, page 232" width="468" height="64" style="width:5.616em;height:auto;vertical-align:-0.040em"> is not uniquely determined, but has an ambiguity of sign, because to a given value of <i>x</i> there corresponds not only the number <img class="inline-scan" src="../../scans/p0257/i007.png" alt="Original inline notation, page 232" width="23" height="49" style="width:0.276em;height:auto;vertical-align:-0.012em"> but also the number <img class="inline-scan" src="../scans/reflow-inline/p0257/i008-1.png" alt="Original inline notation, page 232" width="117" height="62" style="width:1.404em;height:auto;vertical-align:-0.024em"> Since

[![Original typesetting on page 232, passage 7](../../scans/p0257/b007.png)](../../scans/p0257/b007.png)

We can easily express these inverse functions in terms of the logarithm by regarding the quantity <img class="inline-scan" src="../scans/reflow-bands/p0257/b008-0.png" alt="Printed notation, page 232" width="231" height="67" style="width:2.772em;height:auto;vertical-align:-0.029em"> in the definitions

[![Original typesetting, page 232](../scans/reflow-bands/p0257/b008-1.png)](../scans/reflow-bands/p0257/b008-1.png)

as unknown and solving these (quadratic) equations for <img class="inline-scan" src="../../scans/p0257/i009.png" alt="Original inline notation, page 232" width="66" height="42" style="width:0.792em;height:auto;vertical-align:0.012em">

[![Original typesetting on page 232, passage 9](../../scans/p0257/b009.png)](../../scans/p0257/b009.png)

since <img class="inline-scan" src="../scans/reflow-inline/p0257/i010-2.png" alt="Original inline notation, page 232" width="226" height="65" style="width:2.712em;height:auto;vertical-align:-0.024em"> can have only positive values, the square root in the second equation must be taken with the positive sign, whereas in the

[![Original typesetting on page 232, passage 10](../../scans/p0257/b010.png)](../../scans/p0257/b010.png)

<img class="inline-scan" src="../../scans/p0257/i011.png" alt="Original inline notation, page 232" width="19" height="30" style="width:0.268em;height:auto;vertical-align:0.268em"> The symbolic notation <img class="inline-scan" src="../../scans/p0257/i012.png" alt="Original inline notation, page 232" width="261" height="62" style="width:3.685em;height:auto;vertical-align:-0.155em"> etc., is also used; <img class="inline-scan" src="../scans/reflow-inline/p0257/i013-1.png" alt="Original inline notation, page 232" width="77" height="71" style="width:1.087em;height:auto;vertical-align:-0.282em"> footnote, <img class="inline-scan" src="../scans/reflow-inline/p0257/i013-3.png" alt="Original inline notation, page 232" width="167" height="71" style="width:2.358em;height:auto;vertical-align:-0.282em">

[![Original typesetting on page 232, passage 11](../../scans/p0257/b011.png)](../../scans/p0257/b011.png)

<a id="page-258"></a>

## Page 233

[Original page](../../scans/p0258.png)

first either sign is possible (which corresponds to the ambiguity mentioned above). In the logarithmic form, <img class="inline-scan" src="../../scans/p0258/i001.png" alt="Original inline notation, page 233" width="342" height="84" style="width:4.188em;height:auto;vertical-align:-0.294em"> and hence

[![Original typesetting on page 233, passage 1](../../scans/p0258/b001.png)](../../scans/p0258/b001.png)

In the case of <img class="inline-scan" src="../../scans/p0258/i002.png" alt="Original inline notation, page 233" width="315" height="62" style="width:3.857em;height:auto;vertical-align:-0.024em"> the variable <img class="inline-scan" src="../../scans/p0258/i003.png" alt="Original inline notation, page 233" width="40" height="38" style="width:0.490em;height:auto;vertical-align:0.012em"> is restricted to the interval <img class="inline-scan" src="../scans/reflow-inline/p0258/i004-1.png" alt="Original inline notation, page 233" width="228" height="77" style="width:2.792em;height:auto;vertical-align:-0.196em"> whereas <img class="inline-scan" src="../scans/reflow-inline/p0258/i004-3.png" alt="Original inline notation, page 233" width="300" height="77" style="width:3.673em;height:auto;vertical-align:-0.196em"> is defined for all values of <img class="inline-scan" src="../../scans/p0258/i005.png" alt="Original inline notation, page 233" width="60" height="56" style="width:0.735em;height:auto;vertical-align:-0.196em">

Equation (13) gives us two values,

[![Original typesetting on page 233, passage 2](../../scans/p0258/b002.png)](../../scans/p0258/b002.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0258/i007-2.png" alt="Original inline notation, page 233" width="334" height="74" style="width:4.090em;height:auto;vertical-align:-0.184em"> corresponding to the two branches of <img class="inline-scan" src="../scans/reflow-inline/p0258/i008-1.png" alt="Original inline notation, page 233" width="334" height="64" style="width:4.090em;height:auto;vertical-align:-0.049em"> Since

[![Original typesetting on page 233, passage 3](../../scans/p0258/b003.png)](../../scans/p0258/b003.png)

the sum of these two values of <img class="inline-scan" src="../../scans/p0258/i009.png" alt="Original inline notation, page 233" width="313" height="62" style="width:3.833em;height:auto;vertical-align:-0.012em"> is zero, which agrees with the ambiguity in the sign of <img class="inline-scan" src="../../scans/p0258/i010.png" alt="Original inline notation, page 233" width="24" height="50" style="width:0.294em;height:auto;vertical-align:-0.012em"> mentioned before.

The inverses of the hyperbolic tangent and hyperbolic cotangent can be defined analogously, and can also be expressed in terms of logarithms. These functions we denote by <img class="inline-scan" src="../scans/reflow-bands/p0258/b004-0.png" alt="Printed notation, page 233" width="613" height="65" style="width:7.506em;height:auto;vertical-align:-0.042em"> coth <img class="inline-scan" src="../scans/reflow-bands/p0258/b004-1.png" alt="Printed notation, page 233" width="70" height="57" style="width:0.857em;height:auto;vertical-align:-0.176em"> expressing the independent variable everywhere by <img class="inline-scan" src="../scans/reflow-bands/p0258/b004-2.png" alt="Printed notation, page 233" width="62" height="57" style="width:0.759em;height:auto;vertical-align:-0.189em"> we readily obtain

[![Original typesetting, page 233](../scans/reflow-bands/p0258/b004-3.png)](../scans/reflow-bands/p0258/b004-3.png)

The differentiation of these inverse functions may be carried out by the reader himself; he may make use of either the rule for differentiating an inverse function or the chain rule in conjunction with these expressions for the inverse functions in terms of logarithms. If <img class="inline-scan" src="../../scans/p0258/i012.png" alt="Original inline notation, page 233" width="42" height="40" style="width:0.514em;height:auto;vertical-align:0.024em"> is the independent variable, the results are

[![Original typesetting on page 233, passage 5](../../scans/p0258/b005.png)](../../scans/p0258/b005.png)

The last two formulas do not contradict each other, since the first holds only for <img class="inline-scan" src="../../scans/p0258/i013.png" alt="Original inline notation, page 233" width="435" height="70" style="width:5.327em;height:auto;vertical-align:-0.110em"> and the second only for <img class="inline-scan" src="../scans/reflow-inline/p0258/i014-1.png" alt="Original inline notation, page 233" width="279" height="71" style="width:3.416em;height:auto;vertical-align:-0.073em"> and <img class="inline-scan" src="../scans/reflow-inline/p0258/i014-3.png" alt="Original inline notation, page 233" width="219" height="71" style="width:2.682em;height:auto;vertical-align:-0.073em"> The two values of the derivative *dear* <img class="inline-scan" src="../../scans/p0258/i015.png" alt="Original inline notation, page 233" width="376" height="91" style="width:4.604em;height:auto;vertical-align:-0.306em"> expressed by the sign <img class="inline-scan" src="../../scans/p0258/i016.png" alt="Original inline notation, page 233" width="62" height="63" style="width:0.759em;height:auto;vertical-align:-0.147em"> in the first formula, correspond to the two different branches of the

[![Original typesetting on page 233, passage 6](../../scans/p0258/b006.png)](../../scans/p0258/b006.png)

<a id="page-259"></a>

## Page 234

[Original page](../../scans/p0259.png)

<img class="inline-scan" src="../scans/reflow-bands/p0259/b001-0.png" alt="Printed notation, page 234" width="64" height="63" style="width:0.777em;height:auto;vertical-align:-0.054em"> <strong><em>Further</em></strong> <em>Analogies</em>

The similarities between the hyperbolic and the trigonometric functions are no accident. The deeper source of these analogies becomes apparent when we consider these functions for imaginary arguments, as we shall do later in Section <img class="inline-scan" src="../../scans/p0259/i001.png" alt="Original inline notation, page 234" width="159" height="60" style="width:1.852em;height:auto;vertical-align:-0.012em"> We shall then be able to identify <img class="inline-scan" src="../scans/reflow-bands/p0259/b002-0.png" alt="Printed notation, page 234" width="224" height="64" style="width:2.610em;height:auto;vertical-align:-0.027em"> with <img class="inline-scan" src="../scans/reflow-bands/p0259/b002-1.png" alt="Printed notation, page 234" width="683" height="81" style="width:7.957em;height:auto;vertical-align:-0.213em"> with <img class="inline-scan" src="../scans/reflow-bands/p0259/b002-2.png" alt="Printed notation, page 234" width="430" height="86" style="width:5.010em;height:auto;vertical-align:-0.237em"> where <img class="inline-scan" src="../../scans/p0259/i002.png" alt="Original inline notation, page 234" width="357" height="99" style="width:4.159em;height:auto;vertical-align:-0.128em"> This fact makes it evident that every relation involving trigonometric functions has its counterpart for hyperbolic functions. Many of those analogies have interesting geometrical or physical interpretations. (See also Chapter <img class="inline-scan" src="../../scans/p0259/i003.png" alt="Original inline notation, page 234" width="357" height="84" style="width:4.159em;height:auto;vertical-align:-0.268em">

In the above representation of the rectangular hyperbola by the quantity <i>t</i>, we did not ascribe any geometrical meaning to the "param- <img class="inline-scan" src="../scans/p0259/i005.png" alt="Original inline notation, page 234" width="242" height="61" style="width:2.819em;height:auto;vertical-align:-0.035em"> itself. We shall now return to this subject, and encounter a further analogy between the trigonometric and the hyperbolic functions. If we represent the circle with equation <img class="inline-scan" src="../scans/reflow-bands/p0259/b003-0.png" alt="Printed notation, page 234" width="420" height="80" style="width:4.893em;height:auto;vertical-align:-0.214em"> by means of a parameter <i>t</i> in the form <img class="inline-scan" src="../../scans/p0259/i007.png" alt="Original inline notation, page 234" width="731" height="77" style="width:8.517em;height:auto;vertical-align:-0.186em"> we can interpret the quantity <i>t</i> as an angle or as a length of <img class="inline-scan" src="../../scans/p0259/i009.png" alt="Original inline notation, page 234" width="107" height="44" style="width:1.247em;height:auto;vertical-align:-0.012em"> measured along the circumference; we may, however, also regard <img class="inline-scan" src="../../scans/p0259/i010.png" alt="Original inline notation, page 234" width="24" height="50" style="width:0.280em;height:auto;vertical-align:-0.012em"> as twice the area of the circular sector corresponding to that angle, <img class="inline-scan" src="../scans/reflow-inline/p0259/i014-1.png" alt="Original printed text, page 234" width="125" height="84" style="width:1.456em;height:auto;vertical-align:-0.268em"> area being reckoned positive or negative depending on whether the angle is positive or negative.

We now state analogously that for the hyperbolic functions the

[![Original typesetting on page 234, passage 5](../../scans/p0259/b005.png)](../../scans/p0259/b005.png)

shown shaded in Fig. <img class="inline-scan" src="../../scans/p0259/i015.png" alt="Original inline notation, page 234" width="188" height="65" style="width:2.190em;height:auto;vertical-align:-0.035em"> It is this interpretation of <img class="inline-scan" src="../../scans/p0259/i016.png" alt="Original inline notation, page 234" width="23" height="50" style="width:0.268em;height:auto;vertical-align:-0.023em"> in terms of areas that accounts for the names <img class="inline-scan" src="../scans/reflow-bands/p0259/b006-0.png" alt="Printed notation, page 234" width="1148" height="79" style="width:13.375em;height:auto;vertical-align:-0.179em"> given to the inverse hyperbolic functions. <img class="inline-scan" src="../../scans/p0259/i017.png" alt="Original inline notation, page 234" width="26" height="37" style="width:0.303em;height:auto;vertical-align:0.315em"> The proof is obtained without difficulty if we refer the hyperbola to its asymptotes as axes by <img class="inline-scan" src="../scans/p0259/i018.png" alt="Original inline notation, page 234" width="220" height="58" style="width:2.563em;height:auto;vertical-align:-0.198em"> of the transformation of coordinates

[![Original typesetting, page 234](../scans/reflow-bands/p0259/b007-0.png)](../scans/reflow-bands/p0259/b007-0.png)

with these new coordinates the equation of the hyperbola is <img class="inline-scan" src="../scans/reflow-bands/p0259/b007-1.png" alt="Printed notation, page 234" width="270" height="83" style="width:3.146em;height:auto;vertical-align:-0.214em"> Hence the two right triangles <img class="inline-scan" src="../scans/reflow-inline/p0259/i019-1.png" alt="Original inline notation, page 234" width="173" height="78" style="width:2.015em;height:auto;vertical-align:-0.175em"> and <img class="inline-scan" src="../scans/reflow-inline/p0259/i019-3.png" alt="Original inline notation, page 234" width="173" height="78" style="width:2.015em;height:auto;vertical-align:-0.175em"> both have area <img class="inline-scan" src="../../scans/p0259/i020.png" alt="Original inline notation, page 234" width="56" height="80" style="width:0.652em;height:auto;vertical-align:-0.163em"> for the lengths of <img class="inline-scan" src="../scans/reflow-inline/p0259/i021-1.png" alt="Original inline notation, page 234" width="124" height="78" style="width:1.445em;height:auto;vertical-align:-0.210em"> and <img class="inline-scan" src="../scans/reflow-inline/p0259/i021-3.png" alt="Original inline notation, page 234" width="114" height="78" style="width:1.328em;height:auto;vertical-align:-0.210em"> are, respectively, <img class="inline-scan" src="../scans/reflow-inline/p0259/i022-1.png" alt="Original inline notation, page 234" width="41" height="84" style="width:0.478em;height:auto;vertical-align:-0.233em"> and <img class="inline-scan" src="../scans/reflow-inline/p0259/i022-3.png" alt="Original inline notation, page 234" width="164" height="84" style="width:1.911em;height:auto;vertical-align:-0.233em"> and the area in

[![Original typesetting on page 234, passage 8](../../scans/p0259/b008.png)](../../scans/p0259/b008.png)

<img class="inline-scan" src="../../scans/p0259/i023.png" alt="Original inline notation, page 234" width="19" height="30" style="width:0.259em;height:auto;vertical-align:0.232em"> For a different proof, see <img class="inline-scan" src="../scans/p0259/i024.png" alt="Original inline notation, page 234" width="201" height="72" style="width:2.741em;height:auto;vertical-align:-0.300em"> <img class="inline-scan" src="../../scans/p0259/i025.png" alt="Original inline notation, page 234" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.245em"> Just as the notation <img class="inline-scan" src="../../scans/p0259/i026.png" alt="Original inline notation, page 234" width="390" height="42" style="width:5.318em;height:auto;vertical-align:-0.014em"> refers to an <img class="inline-scan" src="../../scans/p0259/i027.png" alt="Original inline notation, page 234" width="93" height="35" style="width:1.268em;height:auto;vertical-align:0.014em"> of the unit circle, so <img class="inline-scan" src="../scans/reflow-inline/p0259/i028-1.png" alt="Original printed text, page 234" width="396" height="54" style="width:5.400em;height:auto;vertical-align:-0.055em"> refers to an <i>area</i> connected with a rectangular hyperbola <img class="inline-scan" src="../scans/reflow-inline/p0259/i031-2.png" alt="Original printed text, page 234" width="378" height="73" style="width:5.154em;height:auto;vertical-align:-0.286em"> Incidentally, <i>t</i> is <i>not</i> the length of the hyperbolic <img class="inline-scan" src="../../scans/p0259/i033.png" alt="Original inline notation, page 234" width="108" height="40" style="width:1.473em;height:auto;vertical-align:-0.027em">

<a id="page-260"></a>

## Page 235

[Original page](../../scans/p0260.png)

[![Hyperbola with its asymptote, axes and shaded sector.](../scans/reviewed/260-sector.png)](../scans/reviewed/260-sector.png)

**Figure 3.12**

[![Hyperbolic functions illustrated on the unit hyperbola.](../scans/reviewed/260-functions.png)](../scans/reviewed/260-functions.png)

**Figure 3.13** To illustrate the hyperbolic functions.

<a id="page-261"></a>

## Page 236

[Original page](../../scans/p0261.png)

question is equal to that of the figure <img class="inline-scan" src="../../scans/p0261/i001.png" alt="Original inline notation, page 236" width="253" height="76" style="width:2.976em;height:auto;vertical-align:-0.188em"> Obviously the coordinates of the points <img class="inline-scan" src="../../scans/p0261/i002.png" alt="Original inline notation, page 236" width="54" height="61" style="width:0.635em;height:auto;vertical-align:-0.012em"> and Bare

[![Original typesetting on page 236, passage 1](../../scans/p0261/b001.png)](../../scans/p0261/b001.png)

respectively, and for double the area of our figure we thus obtain

[![Original typesetting on page 236, passage 2](../../scans/p0261/b002.png)](../../scans/p0261/b002.png)

In conclusion, it may be pointed out that, as shown in Fig. <img class="inline-scan" src="../scans/reflow-inline/p0261/i003-1.png" alt="Original inline notation, page 236" width="161" height="74" style="width:1.894em;height:auto;vertical-align:-0.176em"> the hyperbolic functions can be graphically represented on the hyperbola, just as the trigonometric functions can be represented on the circle.

[![Original typesetting on page 236, passage 3](../../scans/p0261/b003.png)](../../scans/p0261/b003.png)

### 3.6 Maxima and Minima {#chapter-03-s7}

As the first of a great variety of applications we consider the theory of maxima and minima of a function, in conjunction with a geometrical discussion of the second derivative.

<img class="inline-scan" src="../../scans/p0261/i004.png" alt="Original inline notation, page 236" width="62" height="41" style="width:0.783em;height:auto;vertical-align:-0.013em"> *Convexity and Concavity of Curves*

By definition the derivative <img class="inline-scan" src="../../scans/p0261/i005.png" alt="Original inline notation, page 236" width="588" height="82" style="width:6.918em;height:auto;vertical-align:-0.212em"> represents the slope of the curve <img class="inline-scan" src="../../scans/p0261/i006.png" alt="Original inline notation, page 236" width="323" height="86" style="width:3.800em;height:auto;vertical-align:-0.259em"> The derivative of the function <img class="inline-scan" src="../../scans/p0261/i007.png" alt="Original inline notation, page 236" width="175" height="87" style="width:2.059em;height:auto;vertical-align:-0.259em"> or of the slope of the curve <img class="inline-scan" src="../../scans/p0261/i008.png" alt="Original inline notation, page 236" width="301" height="86" style="width:3.541em;height:auto;vertical-align:-0.282em"> is given by the derivative <img class="inline-scan" src="../../scans/p0261/i009.png" alt="Original inline notation, page 236" width="403" height="87" style="width:4.741em;height:auto;vertical-align:-0.282em"> <img class="inline-scan" src="../scans/reflow-inline/p0261/i010-1.png" alt="Original printed text, page 236" width="662" height="83" style="width:7.788em;height:auto;vertical-align:-0.224em"> the <i>second derivative</i> of <i>f</i>(<i>x</i>), and so on. If the second derivative <img class="inline-scan" src="../../scans/p0261/i014.png" alt="Original inline notation, page 236" width="183" height="88" style="width:2.153em;height:auto;vertical-align:-0.271em"> is positive at a point <img class="inline-scan" src="../../scans/p0261/i015.png" alt="Original inline notation, page 236" width="198" height="43" style="width:2.329em;height:auto;vertical-align:-0.012em"> that owing to continuity (which we assume) it is positive in some <img class="inline-scan" src="../scans/reflow-inline/p0261/i019-2.png" alt="Original printed text, page 236" width="517" height="86" style="width:6.082em;height:auto;vertical-align:-0.271em"> of this point <img class="inline-scan" src="../scans/reflow-inline/p0261/i020-2.png" alt="Original inline notation, page 236" width="278" height="84" style="width:3.271em;height:auto;vertical-align:-0.282em"> throughout this neighborhood the derivative <img class="inline-scan" src="../scans/p0261/i021.png" alt="Original inline notation, page 236" width="314" height="89" style="width:3.694em;height:auto;vertical-align:-0.282em"> creases with Increasing values of <img class="inline-scan" src="../../scans/p0261/i022.png" alt="Original inline notation, page 236" width="60" height="42" style="width:0.706em;height:auto;vertical-align:-0.012em"> Hence the curve <img class="inline-scan" src="../../scans/p0261/i023.png" alt="Original inline notation, page 236" width="301" height="84" style="width:3.541em;height:auto;vertical-align:-0.259em"> turns its convex side downwards or is "open" upwards. We call the function <img class="inline-scan" src="../../scans/p0261/i024.png" alt="Original inline notation, page 236" width="152" height="84" style="width:1.788em;height:auto;vertical-align:-0.271em"> or the curve <img class="inline-scan" src="../../scans/p0261/i025.png" alt="Original inline notation, page 236" width="300" height="83" style="width:3.529em;height:auto;vertical-align:-0.271em"> *convex.* If <img class="inline-scan" src="../../scans/p0261/i026.png" alt="Original inline notation, page 236" width="183" height="87" style="width:2.153em;height:auto;vertical-align:-0.271em"> is negative, the curve and

[![Original typesetting on page 236, passage 4](../../scans/p0261/b004.png)](../../scans/p0261/b004.png)

<img class="inline-scan" src="../../scans/p0261/i027.png" alt="Original inline notation, page 236" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.234em"> We make use here of the intuitively obvious observation: a *continuous* function <img class="inline-scan" src="../../scans/p0261/i028.png" alt="Original inline notation, page 236" width="125" height="73" style="width:1.724em;height:auto;vertical-align:-0.276em"> which is positive at a point <img class="inline-scan" src="../../scans/p0261/i029.png" alt="Original inline notation, page 236" width="59" height="46" style="width:0.814em;height:auto;vertical-align:-0.124em"> also is positive for all points of a sufficiently small neighborhood of <img class="inline-scan" src="../../scans/p0261/i030.png" alt="Original inline notation, page 236" width="59" height="45" style="width:0.814em;height:auto;vertical-align:-0.138em"> (as far as they belong to the domain of <img class="inline-scan" src="../../scans/p0261/i031.png" alt="Original inline notation, page 236" width="85" height="73" style="width:1.172em;height:auto;vertical-align:-0.276em"> The formal proof is simple. From the continuity of <img class="inline-scan" src="../scans/p0261/i032.png" alt="Original inline notation, page 236" width="211" height="65" style="width:2.910em;height:auto;vertical-align:-0.290em"> we know that for *every* positive <img class="inline-scan" src="../../scans/p0261/i033.png" alt="Original inline notation, page 236" width="29" height="34" style="width:0.400em;height:auto;vertical-align:0.000em"> the inequality <img class="inline-scan" src="../scans/reflow-bands/p0261/b005-0.png" alt="Printed notation, page 236" width="540" height="78" style="width:7.448em;height:auto;vertical-align:-0.295em"> holds for all <img class="inline-scan" src="../scans/reflow-bands/p0261/b005-1.png" alt="Printed notation, page 236" width="39" height="35" style="width:0.538em;height:auto;vertical-align:0.022em"> in a sufficiently small neighborhood <img class="inline-scan" src="../scans/reflow-inline/p0261/i034-1.png" alt="Original printed text, page 236" width="372" height="70" style="width:5.131em;height:auto;vertical-align:-0.179em"> of the point <img class="inline-scan" src="../scans/reflow-inline/p0261/i035-2.png" alt="Original printed text, page 236" width="78" height="74" style="width:1.076em;height:auto;vertical-align:-0.276em"> Since <img class="inline-scan" src="../scans/reflow-inline/p0261/i035-4.png" alt="Original printed text, page 236" width="312" height="74" style="width:4.304em;height:auto;vertical-align:-0.276em"> we are free to choose for <img class="inline-scan" src="../scans/reflow-inline/p0261/i037-2.png" alt="Original printed text, page 236" width="29" height="53" style="width:0.400em;height:auto;vertical-align:0.028em"> the value

[![Original typesetting on page 236, passage 6](../../scans/p0261/b006.png)](../../scans/p0261/b006.png)

<img class="inline-scan" src="../scans/reflow-inline/p0261/i038-1.png" alt="Original printed text, page 236" width="933" height="87" style="width:12.869em;height:auto;vertical-align:-0.386em"> it follows that <img class="inline-scan" src="../scans/reflow-inline/p0261/i039-2.png" alt="Original printed text, page 236" width="565" height="74" style="width:7.793em;height:auto;vertical-align:-0.234em">

<a id="page-262"></a>

## Page 237

[Original page](../../scans/p0262.png)

[![Figure 3.14](../scans/reflow-figures/0262-001-01.png)](../scans/reflow-figures/0262-001-01.png)

**Figure 3.14** (*a*) *f*″(*x*) > 0. (*b*) *f*″(*x*) < 0.

it lies below the tangent (see Figs. 3.14*a* and 3.14*b*) (cf. Problem 4, p. 200 and Section 5.6).

*Point of Inflection*

Special consideration is required only in points where <img class="inline-scan" src="../../scans/p0262/i001.png" alt="Original inline notation, page 237" width="368" height="83" style="width:4.287em;height:auto;vertical-align:-0.210em"> On passing through such a point the second derivative <img class="inline-scan" src="../../scans/p0262/i002.png" alt="Original inline notation, page 237" width="179" height="87" style="width:2.085em;height:auto;vertical-align:-0.256em"> will generally change its sign. Such a point will then be a point of transition between the two cases just indicated; that is, on one side the tangent is above the curve and on the other side below it, whereas at this point it crosses the curve (see Fig. 3.15). Such a point is called a *point of inflection* of the curve, and the corresponding tangent is called an *inflectional tangent*.

[![Figure 3.15](../scans/reflow-figures/0262-002-01.png)](../scans/reflow-figures/0262-002-01.png)

**Figure 3.15** Point of inflection.

<a id="page-263"></a>

## Page 238

[Original page](../../scans/p0263.png)

The simplest example is given by the function <img class="inline-scan" src="../scans/reflow-bands/p0263/b001-0.png" alt="Printed notation, page 238" width="258" height="78" style="width:3.006em;height:auto;vertical-align:-0.202em"> the cubical parabola, for which the <img class="inline-scan" src="../scans/p0263/i001.png" alt="Original inline notation, page 238" width="201" height="63" style="width:2.342em;height:auto;vertical-align:-0.023em"> itself is an inflectional tangent at the inflection point <img class="inline-scan" src="../../scans/p0263/i002.png" alt="Original inline notation, page 238" width="206" height="60" style="width:2.400em;height:auto;vertical-align:0.000em"> (see Fig. <img class="inline-scan" src="../../scans/p0263/i003.png" alt="Original inline notation, page 238" width="406" height="84" style="width:4.730em;height:auto;vertical-align:-0.268em"> Another example is given by the <img class="inline-scan" src="../scans/reflow-bands/p0263/b002-0.png" alt="Printed notation, page 238" width="768" height="86" style="width:8.948em;height:auto;vertical-align:-0.295em"> for which

[![Original typesetting, page 238](../scans/reflow-bands/p0263/b002-1.png)](../scans/reflow-bands/p0263/b002-1.png)

<img class="inline-scan" src="../scans/reflow-bands/p0263/b002-2.png" alt="Printed notation, page 238" width="1395" height="89" style="width:16.252em;height:auto;vertical-align:-0.260em"> since the sign <img class="inline-scan" src="../scans/reflow-bands/p0263/b002-3.png" alt="Printed notation, page 238" width="262" height="83" style="width:3.052em;height:auto;vertical-align:-0.202em"> changes <img class="inline-scan" src="../scans/p0263/i004.png" alt="Original inline notation, page 238" width="330" height="72" style="width:3.845em;height:auto;vertical-align:-0.151em"> the sine curve has at the origin an inflectional tangent inclined at an angle of <img class="inline-scan" src="../../scans/p0263/i005.png" alt="Original inline notation, page 238" width="81" height="61" style="width:0.944em;height:auto;vertical-align:-0.023em"> degrees to the <img class="inline-scan" src="../scans/p0263/i006.png" alt="Original inline notation, page 238" width="223" height="63" style="width:2.598em;height:auto;vertical-align:-0.035em">

It must, however, be noted that points can exist <img class="inline-scan" src="../scans/reflow-inline/p0263/i007-1.png" alt="Original inline notation, page 238" width="561" height="87" style="width:6.536em;height:auto;vertical-align:-0.268em"> and the sign <img class="inline-scan" src="../../scans/p0263/i008.png" alt="Original inline notation, page 238" width="250" height="86" style="width:2.913em;height:auto;vertical-align:-0.280em"> does not change with increasing <img class="inline-scan" src="../../scans/p0263/i009.png" alt="Original inline notation, page 238" width="60" height="52" style="width:0.699em;height:auto;vertical-align:-0.186em"> while the tangent does not cut the curve but remains entirely on one side of it. For example, the curve <img class="inline-scan" src="../../scans/p0263/i010.png" alt="Original inline notation, page 238" width="235" height="78" style="width:2.738em;height:auto;vertical-align:-0.186em"> lies entirely above the <img class="inline-scan" src="../scans/p0263/i011.png" alt="Original inline notation, page 238" width="223" height="73" style="width:2.598em;height:auto;vertical-align:-0.151em"> although the second derivative <img class="inline-scan" src="../../scans/p0263/i012.png" alt="Original inline notation, page 238" width="453" height="88" style="width:5.278em;height:auto;vertical-align:-0.268em"> vanishes for <img class="inline-scan" src="../../scans/p0263/i013.png" alt="Original inline notation, page 238" width="225" height="61" style="width:2.621em;height:auto;vertical-align:-0.012em">

<img class="inline-scan" src="../../scans/p0263/i014.png" alt="Original inline notation, page 238" width="61" height="60" style="width:0.718em;height:auto;vertical-align:-0.047em"> *Maxima and* <img class="inline-scan" src="../../scans/p0263/i015.png" alt="Original inline notation, page 238" width="634" height="61" style="width:7.459em;height:auto;vertical-align:-0.035em"> *Extrema. Stationary Points*

A function <img class="inline-scan" src="../scans/reflow-inline/p0263/i016-2.png" alt="Original printed text, page 238" width="150" height="79" style="width:1.748em;height:auto;vertical-align:-0.186em"> has a <i>maximum</i> at a point <img class="inline-scan" src="../scans/reflow-inline/p0263/i017-2.png" alt="Original printed text, page 238" width="38" height="85" style="width:0.443em;height:auto;vertical-align:-0.256em"> if the value of <img class="inline-scan" src="../scans/reflow-inline/p0263/i018-2.png" alt="Original printed text, page 238" width="57" height="79" style="width:0.664em;height:auto;vertical-align:-0.186em"> at the point <img class="inline-scan" src="../scans/reflow-inline/p0263/i019-2.png" alt="Original printed text, page 238" width="37" height="85" style="width:0.431em;height:auto;vertical-align:-0.291em"> is not exceeded by the value of <img class="inline-scan" src="../scans/reflow-inline/p0263/i021-2.png" alt="Original printed text, page 238" width="56" height="78" style="width:0.652em;height:auto;vertical-align:-0.198em"> at any other point <i>x</i> of the domain <img class="inline-scan" src="../scans/reflow-inline/p0263/i023-2.png" alt="Original printed text, page 238" width="146" height="80" style="width:1.701em;height:auto;vertical-align:-0.198em"> that <img class="inline-scan" src="../scans/reflow-inline/p0263/i023-4.png" alt="Original printed text, page 238" width="486" height="80" style="width:5.662em;height:auto;vertical-align:-0.198em"> for all <i>x</i> where <img class="inline-scan" src="../scans/reflow-inline/p0263/i024-4.png" alt="Original printed text, page 238" width="115" height="85" style="width:1.340em;height:auto;vertical-align:-0.245em"> defined. 1 Similarly, <img class="inline-scan" src="../scans/reflow-bands/p0263/b003-0.png" alt="Printed notation, page 238" width="59" height="80" style="width:0.687em;height:auto;vertical-align:-0.214em"> has a <em>minimum</em> at <img class="inline-scan" src="../scans/reflow-bands/p0263/b003-1.png" alt="Printed notation, page 238" width="535" height="82" style="width:6.233em;height:auto;vertical-align:-0.190em"> for all <img class="inline-scan" src="../scans/reflow-bands/p0263/b003-2.png" alt="Printed notation, page 238" width="44" height="41" style="width:0.513em;height:auto;vertical-align:0.020em"> in the domain. The word *extrema* is used to cover both maxima and minima.

[![Original typesetting on page 238, passage 4](../../scans/p0263/b004.png)](../../scans/p0263/b004.png)

<img class="inline-scan" src="../../scans/p0263/i025.png" alt="Original inline notation, page 238" width="467" height="76" style="width:5.441em;height:auto;vertical-align:-0.198em"> has minima at <img class="inline-scan" src="../../scans/p0263/i026.png" alt="Original inline notation, page 238" width="280" height="69" style="width:3.262em;height:auto;vertical-align:-0.105em"> and a maximum at <img class="inline-scan" src="../scans/reflow-inline/p0263/i027-1.png" alt="Original inline notation, page 238" width="227" height="64" style="width:2.644em;height:auto;vertical-align:-0.012em"> It is easy to give examples of continuous functions which have no maxima

[![Original typesetting, page 238](../scans/reflow-bands/p0263/b005-0.png)](../scans/reflow-bands/p0263/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0263/b005-1.png" alt="Printed notation, page 238" width="102" height="83" style="width:1.188em;height:auto;vertical-align:-0.238em"> defined for <img class="inline-scan" src="../scans/reflow-bands/p0263/b005-2.png" alt="Printed notation, page 238" width="412" height="72" style="width:4.800em;height:auto;vertical-align:-0.121em"> has no extremum points at all. We recall, however, from Chapter <img class="inline-scan" src="../../scans/p0263/i028.png" alt="Original inline notation, page 238" width="282" height="84" style="width:3.285em;height:auto;vertical-align:-0.291em"> the theorem of Weierstrass, according to which a continuous function defined in a closed finite interval always has a maximum (and similarly a minimum) there.

Our object is to find a means of locating the extrema of a function or curve. This problem which is encountered very frequently in geometry, mechanics, physics, and other fields was one of the principal incentives for the development of the calculus in the seventeenth century.

Calculus does not furnish a direct method for picking out the extrema of a function <img class="inline-scan" src="../../scans/p0263/i029.png" alt="Original inline notation, page 238" width="171" height="79" style="width:1.992em;height:auto;vertical-align:-0.198em"> but it permits us to locate the so-called *relative extremum* points, among which the actual maxima and minima have to occur. The point <img class="inline-scan" src="../../scans/p0263/i030.png" alt="Original inline notation, page 238" width="37" height="71" style="width:0.431em;height:auto;vertical-align:-0.105em"> is a *relative* maximum (minimum) <img class="inline-scan" src="../../scans/p0263/i031.png" alt="Original inline notation, page 238" width="273" height="78" style="width:3.181em;height:auto;vertical-align:-0.163em">

[![Original typesetting on page 238, passage 6](../../scans/p0263/b006.png)](../../scans/p0263/b006.png)

are different from <img class="inline-scan" src="../scans/reflow-inline/p0263/i033-2.png" alt="Original printed text, page 238" width="49" height="60" style="width:0.676em;height:auto;vertical-align:-0.083em">

<a id="page-264"></a>

## Page 239

[Original page](../../scans/p0264.png)

has its greatest (least) value at <img class="inline-scan" src="../../scans/p0264/i001.png" alt="Original inline notation, page 239" width="37" height="72" style="width:0.427em;height:auto;vertical-align:-0.115em"> when compared not with all possible values of <i>f</i>(<i>x</i>) but just with the values of <i>f</i>(<i>x</i>) for <i>x</i> in some *neighborhood* <img class="inline-scan" src="../../scans/p0264/i004.png" alt="Original inline notation, page 239" width="153" height="72" style="width:1.765em;height:auto;vertical-align:-0.092em"> By a neighborhood of the point <img class="inline-scan" src="../../scans/p0264/i005.png" alt="Original inline notation, page 239" width="37" height="71" style="width:0.427em;height:auto;vertical-align:-0.115em"> we mean here any open interval <img class="inline-scan" src="../scans/reflow-bands/p0264/b001-0.png" alt="Printed notation, page 239" width="383" height="85" style="width:4.419em;height:auto;vertical-align:-0.224em"> which contains the point <img class="inline-scan" src="../scans/reflow-bands/p0264/b001-1.png" alt="Printed notation, page 239" width="40" height="74" style="width:0.462em;height:auto;vertical-align:-0.120em"> but may be arbitrarily small. A relative extremum point <img class="inline-scan" src="../scans/reflow-inline/p0264/i007-2.png" alt="Original printed text, page 239" width="38" height="86" style="width:0.438em;height:auto;vertical-align:-0.265em"> of <img class="inline-scan" src="../scans/reflow-inline/p0264/i007-4.png" alt="Original printed text, page 239" width="56" height="86" style="width:0.646em;height:auto;vertical-align:-0.265em"> is then a point which is an extremum point when *f* is restricted to all those points of its domain lying sufficiently close to ξ.¹ Obviously, the extrema of the function are included among the relative extrema. To avoid confusion we shall use the terms *absolute maxima (minima)* for the maxima and minima of <i>f</i> in <img class="inline-scan" src="../scans/reflow-inline/p0264/i016-3.png" alt="Original printed text, page 239" width="79" height="95" style="width:0.911em;height:auto;vertical-align:-0.392em"> entire domain (see Fig. <img class="inline-scan" src="../scans/reflow-inline/p0264/i017-2.png" alt="Original printed text, page 239" width="188" height="88" style="width:2.169em;height:auto;vertical-align:-0.265em">

[![Figure 3.16](../scans/reflow-figures/0264-002-01.png)](../scans/reflow-figures/0264-002-01.png)

**Figure 3.16** Graph of function defined on the interval [*a*, *b*] with relative minima at *x* = *a*, *x*₂, *x*₄, *x*₆, relative maxima at *x*₁, *x*₃, *x*₅, *b*, absolute maximum at *b*, and absolute minimum at *x*₄.

Geometrically speaking, relative maxima and minima, if not located in the end points of the interval of definition, are respectively the wave crests and troughs of the curve. A glance at Fig. <img class="inline-scan" src="../../scans/p0264/i018.png" alt="Original inline notation, page 239" width="141" height="63" style="width:1.627em;height:auto;vertical-align:-0.023em"> shows that the value of a relative maximum at one point <img class="inline-scan" src="../../scans/p0264/i019.png" alt="Original inline notation, page 239" width="69" height="58" style="width:0.796em;height:auto;vertical-align:-0.185em"> may very well be less than the value of a relative minimum at another point <img class="inline-scan" src="../scans/p0264/i020.png" alt="Original inline notation, page 239" width="89" height="56" style="width:1.027em;height:auto;vertical-align:-0.196em"> The diagram also suggests the fact that relative maxima and minima of a continuous function alternate: Between two successive relative maxima there is always located a relative minimum.

Let <img class="inline-scan" src="../scans/reflow-inline/p0264/i021-2.png" alt="Original inline notation, page 239" width="149" height="81" style="width:1.719em;height:auto;vertical-align:-0.196em"> be a differentiable function defined in the closed interval <img class="inline-scan" src="../scans/p0264/i022.png" alt="Original inline notation, page 239" width="396" height="77" style="width:4.569em;height:auto;vertical-align:-0.162em"> We see at once that at a relative extremum point which is

[![Original typesetting on page 239, passage 4](../../scans/p0264/b004.png)](../../scans/p0264/b004.png)

<img class="inline-scan" src="../scans/p0264/i023.png" alt="Original inline notation, page 239" width="22" height="32" style="width:0.300em;height:auto;vertical-align:0.286em"> The formal definition of a relative maximum point; would state that there exists an open interval containing; such that <img class="inline-scan" src="../scans/p0264/i024.png" alt="Original inline notation, page 239" width="350" height="75" style="width:4.773em;height:auto;vertical-align:-0.286em"> for all <img class="inline-scan" src="../scans/p0264/i025.png" alt="Original inline notation, page 239" width="37" height="33" style="width:0.505em;height:auto;vertical-align:0.041em"> of that interval for

[![Original typesetting on page 239, passage 5](../scans/p0264/b005.png)](../scans/p0264/b005.png)

<a id="page-265"></a>

## Page 240

[Original page](../../scans/p0265.png)

[![Original typesetting on page 240, passage 1](../../scans/p0265/b001.png)](../../scans/p0265/b001.png)

located in the interior of the interval the tangent to the curve must be horizontal. (The formal proof is given below.) Hence the condition

[![Original typesetting on page 240, passage 2](../../scans/p0265/b002.png)](../../scans/p0265/b002.png)

is necessary for a relative extremum at the point <img class="inline-scan" src="../scans/reflow-inline/p0265/i001-1.png" alt="Original inline notation, page 240" width="36" height="72" style="width:0.424em;height:auto;vertical-align:-0.106em"> with <img class="inline-scan" src="../scans/reflow-inline/p0265/i001-3.png" alt="Original inline notation, page 240" width="394" height="72" style="width:4.635em;height:auto;vertical-align:-0.106em"> If, <img class="inline-scan" src="../scans/reflow-inline/p0265/i002-2.png" alt="Original inline notation, page 240" width="478" height="84" style="width:5.623em;height:auto;vertical-align:-0.259em"> is a relative extremum and <img class="inline-scan" src="../../scans/p0265/i003.png" alt="Original inline notation, page 240" width="35" height="71" style="width:0.412em;height:auto;vertical-align:-0.106em"> coincides with one of the end points of the interval of definition, the <img class="inline-scan" src="../../scans/p0265/i004.png" alt="Original inline notation, page 240" width="649" height="87" style="width:7.635em;height:auto;vertical-align:-0.271em"> need not hold. We can only say that if the left-hand end point is a relative maximum (minimum) point, the slope <img class="inline-scan" src="../../scans/p0265/i009.png" alt="Original inline notation, page 240" width="172" height="96" style="width:2.024em;height:auto;vertical-align:-0.282em"> of the curve cannot be positive (negative), while if the right-hand end point <img class="inline-scan" src="../../scans/p0265/i010.png" alt="Original inline notation, page 240" width="40" height="63" style="width:0.471em;height:auto;vertical-align:-0.024em"> is a relative maximum (minimum) <img class="inline-scan" src="../../scans/p0265/i011.png" alt="Original inline notation, page 240" width="334" height="88" style="width:3.929em;height:auto;vertical-align:-0.282em"> cannot be negative (positive).

The points at which the tangent to the curve <img class="inline-scan" src="../../scans/p0265/i012.png" alt="Original inline notation, page 240" width="302" height="79" style="width:3.553em;height:auto;vertical-align:-0.188em"> is horizontal, corresponding to the roots <img class="inline-scan" src="../../scans/p0265/i013.png" alt="Original inline notation, page 240" width="36" height="70" style="width:0.424em;height:auto;vertical-align:-0.106em"> of the equation <i>f</i>′(<i>ξ</i>) = 0, are called the

[![Original typesetting on page 240, passage 3](../../scans/p0265/b003.png)](../../scans/p0265/b003.png)

are stationary points. Hence: *an absolute maximum or minimum* <img class="inline-scan" src="../scans/reflow-inline/p0265/i015-1.png" alt="Original inline notation, page 240" width="82" height="79" style="width:1.014em;height:auto;vertical-align:-0.173em"> <i>the</i> *function coincides either with* <img class="inline-scan" src="../../scans/p0265/i016.png" alt="Original inline notation, page 240" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.025em"> *critical point* <img class="inline-scan" src="../../scans/p0265/i017.png" alt="Original inline notation, page 240" width="83" height="77" style="width:1.027em;height:auto;vertical-align:-0.210em"> *the function or with* <img class="inline-scan" src="../../scans/p0265/i018.png" alt="Original inline notation, page 240" width="81" height="42" style="width:0.953em;height:auto;vertical-align:-0.024em"> *end point* <img class="inline-scan" src="../../scans/p0265/i019.png" alt="Original inline notation, page 240" width="82" height="77" style="width:0.965em;height:auto;vertical-align:-0.200em"> *its domain.* In order to locate the absolute maxima (minima) of the function we have only to compare the values <img class="inline-scan" src="../scans/reflow-inline/p0265/i020-1.png" alt="Original inline notation, page 240" width="210" height="78" style="width:2.470em;height:auto;vertical-align:-0.176em"> the critical points and in the two end points and to see which of these values are greatest (least). If <img class="inline-scan" src="../scans/reflow-inline/p0265/i022-2.png" alt="Original printed text, page 240" width="55" height="78" style="width:0.647em;height:auto;vertical-align:-0.200em"> fails at a finite number of points to have a derivative, we have only to add those points to the list of possible locations of an extremum and to check also the values of <img class="inline-scan" src="../scans/reflow-inline/p0265/i029-2.png" alt="Original printed text, page 240" width="56" height="78" style="width:0.659em;height:auto;vertical-align:-0.188em"> at those points. Thus the main labor in determining the extrema of a function is reduced to that of finding the zeros of the derivative of the function, <img class="inline-scan" src="../scans/p0265/i030.png" alt="Original inline notation, page 240" width="206" height="80" style="width:2.424em;height:auto;vertical-align:-0.247em"> usually are finite in number.

To take a simple example, let us determine the largest and smallest

[![Original typesetting, page 240](../scans/reflow-bands/p0265/b004-0.png)](../scans/reflow-bands/p0265/b004-0.png)

Here the critical points, the roots of the <img class="inline-scan" src="../scans/reflow-bands/p0265/b004-1.png" alt="Printed notation, page 240" width="1139" height="91" style="width:13.400em;height:auto;vertical-align:-0.287em"> are located at <img class="inline-scan" src="../scans/reflow-bands/p0265/b004-2.png" alt="Printed notation, page 240" width="592" height="76" style="width:6.965em;height:auto;vertical-align:-0.181em"> Computing the values of <img class="inline-scan" src="../scans/reflow-bands/p0265/b004-3.png" alt="Printed notation, page 240" width="60" height="80" style="width:0.706em;height:auto;vertical-align:-0.193em"> at those points and also at the end points of the interval, we find

[![Original typesetting, page 240](../scans/reflow-bands/p0265/b005-0.png)](../scans/reflow-bands/p0265/b005-0.png)

It is clear that the points <img class="inline-scan" src="../scans/reflow-bands/p0265/b005-1.png" alt="Printed notation, page 240" width="282" height="71" style="width:3.318em;height:auto;vertical-align:-0.111em"> represent relative minima, whereas relative maxima occur at <img class="inline-scan" src="../scans/reflow-inline/p0265/i031-1.png" alt="Original inline notation, page 240" width="207" height="69" style="width:2.435em;height:auto;vertical-align:-0.082em"> and <img class="inline-scan" src="../scans/reflow-inline/p0265/i031-3.png" alt="Original inline notation, page 240" width="309" height="69" style="width:3.635em;height:auto;vertical-align:-0.082em"> The maximum value of the function, assumed in the end points of the interval, is <img class="inline-scan" src="../scans/reflow-inline/p0265/i032-1.png" alt="Original inline notation, page 240" width="127" height="72" style="width:1.494em;height:auto;vertical-align:-0.118em"> the minimum value, assumed in the points <img class="inline-scan" src="../scans/reflow-inline/p0265/i033-1.png" alt="Original inline notation, page 240" width="308" height="74" style="width:3.623em;height:auto;vertical-align:-0.141em"> is <img class="inline-scan" src="../scans/reflow-inline/p0265/i033-3.png" alt="Original inline notation, page 240" width="174" height="74" style="width:2.047em;height:auto;vertical-align:-0.141em"> (see Fig. <img class="inline-scan" src="../../scans/p0265/i034.png" alt="Original inline notation, page 240" width="189" height="77" style="width:2.224em;height:auto;vertical-align:-0.141em">

Without appealing to intuition we can easily prove by purely analytic methods <img class="inline-scan" src="../scans/reflow-bands/p0265/b006-0.png" alt="Printed notation, page 240" width="493" height="84" style="width:5.800em;height:auto;vertical-align:-0.240em"> whenever <img class="inline-scan" src="../scans/reflow-bands/p0265/b006-1.png" alt="Printed notation, page 240" width="40" height="72" style="width:0.471em;height:auto;vertical-align:-0.122em"> is a relative extremum point in the <img class="inline-scan" src="../scans/p0265/i035.png" alt="Original inline notation, page 240" width="261" height="79" style="width:3.071em;height:auto;vertical-align:-0.224em"> of the domain <img class="inline-scan" src="../scans/p0265/i036.png" alt="Original inline notation, page 240" width="598" height="84" style="width:7.035em;height:auto;vertical-align:-0.271em"> differentiable at <img class="inline-scan" src="../scans/reflow-inline/p0265/i037-1.png" alt="Original inline notation, page 240" width="56" height="85" style="width:0.659em;height:auto;vertical-align:-0.235em"> (Compare

<a id="page-266"></a>

## Page 241

[Original page](../../scans/p0266.png)

[![Figure 3.17](../scans/reflow-figures/0266-001-01.png)](../scans/reflow-figures/0266-001-01.png)

**Figure 3.17** *y* = (*x*⁶ − 3*x*²)/10.

the exactly analogous considerations for Rolle's theorem, <img class="inline-scan" src="../scans/reflow-inline/p0266/i001-1.png" alt="Original inline notation, page 241" width="269" height="83" style="width:3.165em;height:auto;vertical-align:-0.294em"> If the function <img class="inline-scan" src="../../scans/p0266/i002.png" alt="Original inline notation, page 241" width="149" height="82" style="width:1.753em;height:auto;vertical-align:-0.212em"> has a relative maximum at the point <img class="inline-scan" src="../../scans/p0266/i003.png" alt="Original inline notation, page 241" width="57" height="75" style="width:0.671em;height:auto;vertical-align:-0.176em"> then for all sufficiently small values of <img class="inline-scan" src="../../scans/p0266/i004.png" alt="Original inline notation, page 241" width="40" height="63" style="width:0.471em;height:auto;vertical-align:0.000em"> different from zero the expression

[![Original typesetting, page 241](../scans/reflow-bands/p0266/b002-0.png)](../scans/reflow-bands/p0266/b002-0.png)

for <img class="inline-scan" src="../scans/reflow-bands/p0266/b002-1.png" alt="Printed notation, page 241" width="230" height="77" style="width:2.706em;height:auto;vertical-align:-0.170em"> whereas

[![Original typesetting, page 241](../scans/reflow-bands/p0266/b002-2.png)](../scans/reflow-bands/p0266/b002-2.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0266/i005-2.png" alt="Original inline notation, page 241" width="227" height="72" style="width:2.671em;height:auto;vertical-align:-0.118em"> Thus if <img class="inline-scan" src="../../scans/p0266/i006.png" alt="Original inline notation, page 241" width="41" height="63" style="width:0.482em;height:auto;vertical-align:-0.012em"> tends to zero through positive values, the limit cannot be positive, whereas if <img class="inline-scan" src="../../scans/p0266/i007.png" alt="Original inline notation, page 241" width="40" height="64" style="width:0.471em;height:auto;vertical-align:0.000em"> tends to zero through negative values, the limit cannot be negative. However, since we have assumed that the derivative at <img class="inline-scan" src="../../scans/p0266/i008.png" alt="Original inline notation, page 241" width="38" height="70" style="width:0.447em;height:auto;vertical-align:-0.106em"> exists, these two limits must be equal to one another, and, in fact, to the value <img class="inline-scan" src="../../scans/p0266/i009.png" alt="Original inline notation, page 241" width="195" height="81" style="width:2.294em;height:auto;vertical-align:-0.176em"> which therefore can only be zero; we must <img class="inline-scan" src="../scans/reflow-inline/p0266/i010-2.png" alt="Original inline notation, page 241" width="524" height="82" style="width:6.165em;height:auto;vertical-align:-0.188em"> A similar proof holds for a relative minimum. The proof also shows that if the left-hand end point <img class="inline-scan" src="../../scans/p0266/i011.png" alt="Original inline notation, page 241" width="203" height="71" style="width:2.388em;height:auto;vertical-align:-0.094em"> is a relative maximum (minimum) point, then at <img class="inline-scan" src="../scans/reflow-bands/p0266/b003-0.png" alt="Printed notation, page 241" width="947" height="89" style="width:11.141em;height:auto;vertical-align:-0.274em"> if the right-hand end point <img class="inline-scan" src="../../scans/p0266/i012.png" alt="Original inline notation, page 241" width="38" height="62" style="width:0.447em;height:auto;vertical-align:0.012em"> is a relative maximum (minimum) point, then

[![Original typesetting on page 241, passage 4](../../scans/p0266/b004.png)](../../scans/p0266/b004.png)

<a id="page-267"></a>

## Page 242

[Original page](../../scans/p0267.png)

The condition <img class="inline-scan" src="../scans/reflow-bands/p0267/b001-0.png" alt="Printed notation, page 242" width="341" height="83" style="width:4.051em;height:auto;vertical-align:-0.218em"> characterizing the critical points is by no means sufficient for the occurrence of a relative extremum. There may be points at which the derivative vanishes, that is, at which the tangent is horizontal, although the curve has neither a relative maximum nor minimum there. This occurs if at the given point the curve has a *horizontal inflectional tangent* cutting it, as in the example of the function <img class="inline-scan" src="../scans/reflow-bands/p0267/b002-0.png" alt="Printed notation, page 242" width="236" height="77" style="width:2.804em;height:auto;vertical-align:-0.182em"> at the point <img class="inline-scan" src="../scans/reflow-bands/p0267/b002-1.png" alt="Printed notation, page 242" width="226" height="63" style="width:2.685em;height:auto;vertical-align:-0.039em">

The following test gives the conditions under which a critical point is a point of relative maximum or minimum. It applies to a continuous function <i>f</i>, having a continuous derivative <img class="inline-scan" src="../../scans/p0267/i002.png" alt="Original inline notation, page 242" width="79" height="86" style="width:0.939em;height:auto;vertical-align:-0.273em"> which vanishes at most <img class="inline-scan" src="../scans/p0267/i003.png" alt="Original inline notation, page 242" width="315" height="84" style="width:3.743em;height:auto;vertical-align:-0.250em"> number of points or, more generally to differentiable functions <i>f</i> for which <img class="inline-scan" src="../scans/reflow-inline/p0267/i004-3.png" alt="Original printed text, page 242" width="79" height="86" style="width:0.939em;height:auto;vertical-align:-0.238em"> changes sign at most at a finite number of points:

<i>The function f</i>(<i>x</i>) <i>has</i> <i>a</i> *relative extremum at an interior point* <img class="inline-scan" src="../scans/reflow-inline/p0267/i009-1.png" alt="Original inline notation, page 242" width="37" height="79" style="width:0.467em;height:auto;vertical-align:-0.253em"> <i>of its</i> <em>domain</em> <img class="inline-scan" src="../scans/reflow-bands/p0267/b003-0.png" alt="Printed notation, page 242" width="218" height="86" style="width:2.754em;height:auto;vertical-align:-0.307em"> <em>only</em> <img class="inline-scan" src="../scans/reflow-bands/p0267/b003-1.png" alt="Printed notation, page 242" width="717" height="88" style="width:9.057em;height:auto;vertical-align:-0.307em"> <em>changes sign</em> <img class="inline-scan" src="../scans/reflow-bands/p0267/b003-2.png" alt="Printed notation, page 242" width="135" height="44" style="width:1.705em;height:auto;vertical-align:-0.055em"> <em>passes through</em> *this point; in particular, the function has* <img class="inline-scan" src="../../scans/p0267/i010.png" alt="Original inline notation, page 242" width="40" height="41" style="width:0.505em;height:auto;vertical-align:-0.025em"> *relative minimum* <i>if near</i> <img class="inline-scan" src="../scans/reflow-inline/p0267/i011-2.png" alt="Original inline notation, page 242" width="38" height="84" style="width:0.480em;height:auto;vertical-align:-0.303em"> *the derivative is negative to the left of* <img class="inline-scan" src="../../scans/p0267/i012.png" alt="Original inline notation, page 242" width="38" height="69" style="width:0.480em;height:auto;vertical-align:-0.101em"> *and positive to the right, whereas* <img class="inline-scan" src="../scans/p0267/i013.png" alt="Original inline notation, page 242" width="60" height="58" style="width:0.758em;height:auto;vertical-align:-0.013em"> *the contrary case it* <i>has</i> <i>a</i> <i>maximum.</i>

We prove this rigorously by using the mean value theorem. First, we observe that to the left and right of <img class="inline-scan" src="../scans/reflow-bands/p0267/b004-0.png" alt="Printed notation, page 242" width="38" height="73" style="width:0.451em;height:auto;vertical-align:-0.112em"> there exist intervals <img class="inline-scan" src="../scans/reflow-bands/p0267/b004-1.png" alt="Printed notation, page 242" width="400" height="80" style="width:4.752em;height:auto;vertical-align:-0.207em"> and <img class="inline-scan" src="../scans/reflow-bands/p0267/b004-2.png" alt="Printed notation, page 242" width="421" height="80" style="width:5.002em;height:auto;vertical-align:-0.183em"> in each of which <img class="inline-scan" src="../scans/reflow-bands/p0267/b004-3.png" alt="Printed notation, page 242" width="175" height="83" style="width:2.079em;height:auto;vertical-align:-0.207em"> has only one sign, since <img class="inline-scan" src="../scans/reflow-bands/p0267/b004-4.png" alt="Printed notation, page 242" width="80" height="82" style="width:0.950em;height:auto;vertical-align:-0.195em"> vanishes only at finite number of points. (Here <img class="inline-scan" src="../scans/reflow-inline/p0267/i015-1.png" alt="Original inline notation, page 242" width="63" height="78" style="width:0.748em;height:auto;vertical-align:-0.202em"> and <img class="inline-scan" src="../scans/reflow-inline/p0267/i015-3.png" alt="Original inline notation, page 242" width="64" height="78" style="width:0.760em;height:auto;vertical-align:-0.202em"> can be taken as the points nearest to <img class="inline-scan" src="../scans/p0267/i016.png" alt="Original inline notation, page 242" width="450" height="87" style="width:5.347em;height:auto;vertical-align:-0.261em"> vanishes, if such points exist.) If

[![Original typesetting, page 242](../scans/reflow-bands/p0267/b005-0.png)](../scans/reflow-bands/p0267/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0267/b005-1.png" alt="Printed notation, page 242" width="675" height="90" style="width:8.020em;height:auto;vertical-align:-0.290em"> has the same sign for all numerically small values of <i>h</i>, whether <i>h</i> is positive or negative, so that <img class="inline-scan" src="../../scans/p0267/i018.png" alt="Original inline notation, page 242" width="37" height="70" style="width:0.440em;height:auto;vertical-align:-0.095em"> is a relative extremum. <img class="inline-scan" src="../scans/reflow-bands/p0267/b006-0.png" alt="Printed notation, page 242" width="233" height="88" style="width:2.768em;height:auto;vertical-align:-0.289em"> has the same sign in both intervals, then <img class="inline-scan" src="../scans/reflow-bands/p0267/b006-1.png" alt="Printed notation, page 242" width="396" height="90" style="width:4.705em;height:auto;vertical-align:-0.301em"> changes sign when <img class="inline-scan" src="../scans/reflow-bands/p0267/b006-2.png" alt="Printed notation, page 242" width="41" height="66" style="width:0.487em;height:auto;vertical-align:-0.028em"> does, so <img class="inline-scan" src="../scans/reflow-bands/p0267/b006-3.png" alt="Printed notation, page 242" width="467" height="81" style="width:5.549em;height:auto;vertical-align:-0.218em"> is greater <img class="inline-scan" src="../scans/reflow-bands/p0267/b006-4.png" alt="Printed notation, page 242" width="320" height="81" style="width:3.802em;height:auto;vertical-align:-0.230em"> on one side and less <img class="inline-scan" src="../../scans/p0267/i019.png" alt="Original inline notation, page 242" width="314" height="79" style="width:3.731em;height:auto;vertical-align:-0.226em"> on the other side, and there is no extreme value. Our theorem is thus proved.

At the same time we see that *the value* <img class="inline-scan" src="../../scans/p0267/i020.png" alt="Original inline notation, page 242" width="240" height="80" style="width:2.961em;height:auto;vertical-align:-0.247em"> *the greatest or least*

[![Original typesetting, page 242](../scans/reflow-bands/p0267/b007-0.png)](../scans/reflow-bands/p0267/b007-0.png)

<em>itself.</em>

The mean value theorem on which this proof is based can still be used <img class="inline-scan" src="../scans/reflow-bands/p0267/b007-1.png" alt="Printed notation, page 242" width="210" height="80" style="width:2.495em;height:auto;vertical-align:-0.207em"> is not differentiable at an end point of the interval in which it is applied, provided <img class="inline-scan" src="../../scans/p0267/i021.png" alt="Original inline notation, page 242" width="293" height="78" style="width:3.481em;height:auto;vertical-align:-0.190em"> is differentiable at all the other points of the interval; hence this proof still holds if <img class="inline-scan" src="../../scans/p0267/i022.png" alt="Original inline notation, page 242" width="175" height="81" style="width:2.079em;height:auto;vertical-align:-0.190em"> does not exist at <img class="inline-scan" src="../../scans/p0267/i023.png" alt="Original inline notation, page 242" width="226" height="70" style="width:2.685em;height:auto;vertical-align:-0.107em"> For example, the function <img class="inline-scan" src="../../scans/p0267/i024.png" alt="Original inline notation, page 242" width="246" height="77" style="width:2.923em;height:auto;vertical-align:-0.178em"> has a minimum at <img class="inline-scan" src="../../scans/p0267/i025.png" alt="Original inline notation, page 242" width="228" height="72" style="width:2.709em;height:auto;vertical-align:-0.107em">

[![Original typesetting on page 242, passage 8](../../scans/p0267/b008.png)](../../scans/p0267/b008.png)

The function <img class="inline-scan" src="../../scans/p0267/i026.png" alt="Original inline notation, page 242" width="323" height="97" style="width:3.838em;height:auto;vertical-align:-0.190em"> likewise has a minimum at the point <img class="inline-scan" src="../../scans/p0267/i027.png" alt="Original inline notation, page 242" width="227" height="73" style="width:2.697em;height:auto;vertical-align:-0.119em"> even though its derivative <img class="inline-scan" src="../../scans/p0267/i028.png" alt="Original inline notation, page 242" width="177" height="87" style="width:2.103em;height:auto;vertical-align:-0.226em"> is infinite there <img class="inline-scan" src="../scans/reflow-inline/p0267/i029-1.png" alt="Original inline notation, page 242" width="110" height="86" style="width:1.307em;height:auto;vertical-align:-0.273em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0267/i029-3.png" alt="Original inline notation, page 242" width="463" height="86" style="width:5.501em;height:auto;vertical-align:-0.273em">

<a id="page-268"></a>

## Page 243

[Original page](../../scans/p0268.png)

The simplest method for deciding whether a critical point <img class="inline-scan" src="../scans/reflow-inline/p0268/i001-1.png" alt="Original inline notation, page 243" width="38" height="70" style="width:0.452em;height:auto;vertical-align:-0.119em"> is a relative maximum or minimum involves the *second derivative* at that point. It is intuitively clear that if <img class="inline-scan" src="../scans/reflow-bands/p0268/b001-0.png" alt="Printed notation, page 243" width="363" height="83" style="width:4.313em;height:auto;vertical-align:-0.218em"> then <img class="inline-scan" src="../scans/reflow-bands/p0268/b001-1.png" alt="Printed notation, page 243" width="60" height="78" style="width:0.713em;height:auto;vertical-align:-0.218em"> has a relative maximum at <img class="inline-scan" src="../scans/reflow-bands/p0268/b001-2.png" alt="Printed notation, page 243" width="496" height="81" style="width:5.893em;height:auto;vertical-align:-0.183em"> and a relative minimum <img class="inline-scan" src="../scans/reflow-bands/p0268/b001-3.png" alt="Printed notation, page 243" width="430" height="83" style="width:5.109em;height:auto;vertical-align:-0.195em"> For in the first case the curve in the neighborhood of this point lies completely below the tangent, and in the second case completely above the tangent. This result follows analytically from the preceding test, provided that <i>f</i>(<i>x</i>) and <img class="inline-scan" src="../scans/reflow-inline/p0268/i002-3.png" alt="Original inline notation, page 243" width="162" height="87" style="width:1.925em;height:auto;vertical-align:-0.261em"> are continuous and that <img class="inline-scan" src="../../scans/p0268/i003.png" alt="Original inline notation, page 243" width="182" height="87" style="width:2.162em;height:auto;vertical-align:-0.273em"> exists. For

[![Original typesetting, page 243](../scans/reflow-bands/p0268/b002-0.png)](../scans/reflow-bands/p0268/b002-0.png)

It follows that <img class="inline-scan" src="../scans/reflow-bands/p0268/b002-1.png" alt="Printed notation, page 243" width="575" height="85" style="width:6.832em;height:auto;vertical-align:-0.231em"> for all <img class="inline-scan" src="../scans/reflow-bands/p0268/b002-2.png" alt="Printed notation, page 243" width="210" height="74" style="width:2.495em;height:auto;vertical-align:-0.124em"> which are sufficiently small in absolute value; <img class="inline-scan" src="../scans/reflow-bands/p0268/b002-3.png" alt="Printed notation, page 243" width="769" height="83" style="width:9.137em;height:auto;vertical-align:-0.207em"> have the same sign in a neighborhood <img class="inline-scan" src="../scans/reflow-bands/p0268/b002-4.png" alt="Printed notation, page 243" width="413" height="73" style="width:4.907em;height:auto;vertical-align:-0.147em"> near <img class="inline-scan" src="../scans/reflow-bands/p0268/b002-5.png" alt="Printed notation, page 243" width="729" height="82" style="width:8.661em;height:auto;vertical-align:-0.219em"> must be negative for <i>x</i> to the left of <img class="inline-scan" src="../../scans/p0268/i005.png" alt="Original inline notation, page 243" width="56" height="74" style="width:0.665em;height:auto;vertical-align:-0.154em"> and positive for <img class="inline-scan" src="../../scans/p0268/i006.png" alt="Original inline notation, page 243" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> to the right of <img class="inline-scan" src="../scans/reflow-inline/p0268/i007-1.png" alt="Original inline notation, page 243" width="67" height="76" style="width:0.796em;height:auto;vertical-align:-0.178em"> this implies that there is a relative minimum at <img class="inline-scan" src="../../scans/p0268/i008.png" alt="Original inline notation, page 243" width="56" height="71" style="width:0.665em;height:auto;vertical-align:-0.131em">

The situation is particularly simple in case <img class="inline-scan" src="../../scans/p0268/i009.png" alt="Original inline notation, page 243" width="181" height="81" style="width:2.150em;height:auto;vertical-align:-0.202em"> is of one and the same sign throughout the interval <img class="inline-scan" src="../scans/reflow-bands/p0268/b003-0.png" alt="Printed notation, page 243" width="637" height="80" style="width:7.568em;height:auto;vertical-align:-0.206em"> defined:

<i>A</i> <i>point</i> <img class="inline-scan" src="../scans/reflow-inline/p0268/i010-3.png" alt="Original printed text, page 243" width="37" height="85" style="width:0.458em;height:auto;vertical-align:-0.309em"> <i>at</i> <i>which</i> <img class="inline-scan" src="../scans/reflow-inline/p0268/i011-2.png" alt="Original printed text, page 243" width="76" height="81" style="width:0.940em;height:auto;vertical-align:-0.210em"> <i>vanishes</i> <i>is</i> <i>a</i> <i>maximum</i> <i>point</i> <img class="inline-scan" src="../scans/reflow-inline/p0268/i013-2.png" alt="Original printed text, page 243" width="573" height="86" style="width:7.089em;height:auto;vertical-align:-0.272em"> *throughout the interval (or* <img class="inline-scan" src="../scans/p0268/i014.png" alt="Original inline notation, page 243" width="63" height="84" style="width:0.779em;height:auto;vertical-align:-0.285em"> *its curve is concave), and* <i>a</i> <i>minimum</i>

[![Original typesetting, page 243](../scans/reflow-bands/p0268/b004-0.png)](../scans/reflow-bands/p0268/b004-0.png)

<em>convex).</em>

Indeed, if <img class="inline-scan" src="../scans/reflow-bands/p0268/b004-1.png" alt="Printed notation, page 243" width="352" height="83" style="width:4.182em;height:auto;vertical-align:-0.219em"> the function <img class="inline-scan" src="../scans/reflow-bands/p0268/b004-2.png" alt="Printed notation, page 243" width="174" height="83" style="width:2.067em;height:auto;vertical-align:-0.219em"> is monotonic decreasing, hence has <img class="inline-scan" src="../scans/reflow-bands/p0268/b004-3.png" alt="Printed notation, page 243" width="40" height="71" style="width:0.475em;height:auto;vertical-align:-0.124em"> as its only zero. <img class="inline-scan" src="../scans/reflow-bands/p0268/b004-4.png" alt="Printed notation, page 243" width="1166" height="83" style="width:13.853em;height:auto;vertical-align:-0.207em"> whereas <img class="inline-scan" src="../scans/reflow-bands/p0268/b004-5.png" alt="Printed notation, page 243" width="810" height="84" style="width:9.624em;height:auto;vertical-align:-0.242em"> By the mean value theorem this implies again <img class="inline-scan" src="../scans/reflow-inline/p0268/i016-1.png" alt="Original printed text, page 243" width="567" height="78" style="width:6.736em;height:auto;vertical-align:-0.226em"> for <img class="inline-scan" src="../scans/reflow-inline/p0268/i016-3.png" alt="Original printed text, page 243" width="227" height="78" style="width:2.697em;height:auto;vertical-align:-0.226em"> so that <img class="inline-scan" src="../scans/reflow-inline/p0268/i017-2.png" alt="Original printed text, page 243" width="37" height="70" style="width:0.440em;height:auto;vertical-align:-0.131em"> turns out to be a strict maximum point. The minimum of <i>f</i> must coincide with one of the end points since there is no other critical point besides <img class="inline-scan" src="../../scans/p0268/i023.png" alt="Original inline notation, page 243" width="55" height="71" style="width:0.653em;height:auto;vertical-align:-0.107em"> The same argument applies <img class="inline-scan" src="../scans/reflow-bands/p0268/b005-0.png" alt="Printed notation, page 243" width="454" height="80" style="width:5.394em;height:auto;vertical-align:-0.194em"> in the interval.

*Examples*

<em>Example</em> <img class="inline-scan" src="../scans/reflow-bands/p0268/b006-0.png" alt="Printed notation, page 243" width="57" height="62" style="width:0.677em;height:auto;vertical-align:-0.041em"> Of all triangles with given base and given area, to find that with the least perimeter.

To solve this problem, we take the <img class="inline-scan" src="../scans/p0268/i024.png" alt="Original inline notation, page 243" width="203" height="62" style="width:2.412em;height:auto;vertical-align:-0.024em"> along the given base <img class="inline-scan" src="../../scans/p0268/i025.png" alt="Original inline notation, page 243" width="115" height="61" style="width:1.366em;height:auto;vertical-align:0.000em"> and the middle point of <img class="inline-scan" src="../../scans/p0268/i026.png" alt="Original inline notation, page 243" width="114" height="59" style="width:1.354em;height:auto;vertical-align:0.000em"> as the origin (Fig. <img class="inline-scan" src="../scans/reflow-inline/p0268/i027-1.png" alt="Original inline notation, page 243" width="187" height="78" style="width:2.222em;height:auto;vertical-align:-0.190em"> If <i>C</i> is the vertex of the triangle, <img class="inline-scan" src="../../scans/p0268/i028.png" alt="Original inline notation, page 243" width="39" height="61" style="width:0.463em;height:auto;vertical-align:-0.024em"> its altitude (which is fixed by the area and the base), and <img class="inline-scan" src="../scans/reflow-inline/p0268/i029-2.png" alt="Original inline notation, page 243" width="180" height="78" style="width:2.139em;height:auto;vertical-align:-0.202em"> are the coordinates of the vertex, then the sum of the two sides <img class="inline-scan" src="../scans/reflow-inline/p0268/i030-2.png" alt="Original inline notation, page 243" width="121" height="64" style="width:1.438em;height:auto;vertical-align:-0.024em"> and <img class="inline-scan" src="../scans/reflow-inline/p0268/i030-4.png" alt="Original inline notation, page 243" width="117" height="64" style="width:1.390em;height:auto;vertical-align:-0.024em"> of the triangle is given by

[![Original typesetting on page 243, passage 7](../../scans/p0268/b007.png)](../../scans/p0268/b007.png)

<a id="page-269"></a>

## Page 244

[Original page](../../scans/p0269.png)

[![Figure 3.18](../scans/reflow-figures/0269-001-01.png)](../scans/reflow-figures/0269-001-01.png)

**Figure 3.18**

where <img class="inline-scan" src="../scans/reflow-inline/p0269/i001-2.png" alt="Original inline notation, page 244" width="81" height="62" style="width:0.992em;height:auto;vertical-align:0.000em"> is the length of the base. From this we obtain

[![Original typesetting, page 244](../scans/reflow-bands/p0269/b002-0.png)](../scans/reflow-bands/p0269/b002-0.png)

We see at once <img class="inline-scan" src="../scans/reflow-bands/p0269/b002-1.png" alt="Printed notation, page 244" width="94" height="81" style="width:1.151em;height:auto;vertical-align:-0.238em"> that <img class="inline-scan" src="../scans/reflow-bands/p0269/b002-2.png" alt="Printed notation, page 244" width="176" height="83" style="width:2.155em;height:auto;vertical-align:-0.238em"> vanishes, and <img class="inline-scan" src="../scans/reflow-bands/p0269/b002-3.png" alt="Printed notation, page 244" width="97" height="79" style="width:1.188em;height:auto;vertical-align:-0.238em"> that <img class="inline-scan" src="../scans/reflow-bands/p0269/b002-4.png" alt="Printed notation, page 244" width="182" height="82" style="width:2.229em;height:auto;vertical-align:-0.250em"> is always positive; hence at <img class="inline-scan" src="../../scans/p0269/i002.png" alt="Original inline notation, page 244" width="207" height="60" style="width:2.535em;height:auto;vertical-align:-0.024em"> there is a least value (see <img class="inline-scan" src="../scans/p0269/i003.png" alt="Original inline notation, page 244" width="263" height="83" style="width:3.220em;height:auto;vertical-align:-0.294em"> This least value is accordingly given by the isosceles triangle.

Similarly, we find that of all the triangles with a given perimeter and a given base the isosceles triangle has the greatest area.

<i>Example</i> 2. To find a point on a given straight line such that the sum of its distances from two given fixed points is a minimum.

Let there be given a straight line and two fixed points <i>A</i> and <i>B</i> on the same side of the line. We wish to find a <img class="inline-scan" src="../scans/p0269/i006.png" alt="Original inline notation, page 244" width="256" height="84" style="width:3.135em;height:auto;vertical-align:-0.282em"> on the straight line such that the distance <img class="inline-scan" src="../scans/reflow-bands/p0269/b003-0.png" alt="Printed notation, page 244" width="346" height="69" style="width:4.237em;height:auto;vertical-align:-0.115em"> has the least possible value. <img class="inline-scan" src="../scans/reflow-bands/p0269/b003-1.png" alt="Printed notation, page 244" width="24" height="38" style="width:0.294em;height:auto;vertical-align:0.313em">

We take the given line as the <img class="inline-scan" src="../scans/p0269/i007.png" alt="Original inline notation, page 244" width="202" height="62" style="width:2.473em;height:auto;vertical-align:0.000em"> and use the notation of Fig. <img class="inline-scan" src="../../scans/p0269/i008.png" alt="Original inline notation, page 244" width="161" height="63" style="width:1.971em;height:auto;vertical-align:-0.012em"> Then the distance in question is given by

[![Original typesetting on page 244, passage 4](../../scans/p0269/b004.png)](../../scans/p0269/b004.png)

1 If <i>A</i> and <i>B</i> lie on opposite sides of the line, <img class="inline-scan" src="../../scans/p0269/i010.png" alt="Original inline notation, page 244" width="47" height="49" style="width:0.671em;height:auto;vertical-align:0.014em"> obviously is just the intersection of the line with the segment <img class="inline-scan" src="../../scans/p0269/i011.png" alt="Original inline notation, page 244" width="111" height="50" style="width:1.586em;height:auto;vertical-align:0.000em">

<a id="page-270"></a>

## Page 245

[Original page](../../scans/p0270.png)

[![Figure 3.19](../scans/reflow-figures/0270-001-01.png)](../scans/reflow-figures/0270-001-01.png)

**Figure 3.19** Law of reflection.

and we obtain

[![Original typesetting, page 245](../scans/reflow-bands/p0270/b002-0.png)](../scans/reflow-bands/p0270/b002-0.png)

The <img class="inline-scan" src="../scans/reflow-bands/p0270/b002-1.png" alt="Printed notation, page 245" width="661" height="91" style="width:7.701em;height:auto;vertical-align:-0.308em"> means

[![Original typesetting, page 245](../scans/reflow-bands/p0270/b002-2.png)](../scans/reflow-bands/p0270/b002-2.png)

hence the two lines <img class="inline-scan" src="../scans/reflow-inline/p0270/i001-1.png" alt="Original inline notation, page 245" width="107" height="61" style="width:1.247em;height:auto;vertical-align:-0.023em"> and <img class="inline-scan" src="../scans/reflow-inline/p0270/i001-3.png" alt="Original inline notation, page 245" width="109" height="61" style="width:1.270em;height:auto;vertical-align:-0.023em"> must form equal angles with the given line. The positive sign of <img class="inline-scan" src="../../scans/p0270/i002.png" alt="Original inline notation, page 245" width="182" height="81" style="width:2.120em;height:auto;vertical-align:-0.210em"> shows us that we really have a least value.

The solution of this problem is closely connected with the optical law of reflection. By an important principle of optics, known as <img class="inline-scan" src="../scans/p0270/i003.png" alt="Original inline notation, page 245" width="309" height="62" style="width:3.600em;height:auto;vertical-align:-0.012em"> *principle of least time,* the path of a light ray is determined by the property that the time the light takes to go from a point <i>A</i> to a point <i>B</i> under the given conditions must be the least possible. If the condition is imposed that a ray <img class="inline-scan" src="../scans/p0270/i009.png" alt="Original inline notation, page 245" width="252" height="83" style="width:2.936em;height:auto;vertical-align:-0.245em"> shall on its way from <i>A</i> to <i>B</i> pass through some point on a given straight line (say on a mirror), we see that the shortest time will be taken along the ray for which the "angle of incidence" is equal to the "angle of reflection."

<a id="page-271"></a>

## Page 246

[Original page](../../scans/p0271.png)

[![Original typesetting on page 246, passage 1](../../scans/p0271/b001.png)](../../scans/p0271/b001.png)

<i>A</i> and <i>B</i> on opposite sides of the <img class="inline-scan" src="../scans/p0271/i002.png" alt="Original inline notation, page 246" width="224" height="61" style="width:2.661em;height:auto;vertical-align:0.000em"> What is the path from <i>A</i> to <i>B</i> requiring the shortest possible time if the velocity on one side of the <img class="inline-scan" src="../scans/reflow-inline/p0271/i004-1.png" alt="Original inline notation, page 246" width="201" height="76" style="width:2.388em;height:auto;vertical-align:-0.190em"> is <img class="inline-scan" src="../scans/reflow-inline/p0271/i004-3.png" alt="Original inline notation, page 246" width="60" height="76" style="width:0.713em;height:auto;vertical-align:-0.190em"> and on the other side <img class="inline-scan" src="../scans/p0271/i005.png" alt="Original inline notation, page 246" width="106" height="76" style="width:1.259em;height:auto;vertical-align:-0.190em">

Clearly, this shortest path must consist of two portions of straight lines meeting one another at a point <img class="inline-scan" src="../../scans/p0271/i006.png" alt="Original inline notation, page 246" width="53" height="59" style="width:0.630em;height:auto;vertical-align:-0.012em"> on the <img class="inline-scan" src="../scans/p0271/i007.png" alt="Original inline notation, page 246" width="223" height="62" style="width:2.650em;height:auto;vertical-align:-0.024em"> Using the notation of Fig. 3.20, we obtain the two expressions √(*h*² + *x*²) and √(*h*₁² + (*a* − *x*)²) for the lengths <img class="inline-scan" src="../../scans/p0271/i008.png" alt="Original inline notation, page 246" width="290" height="71" style="width:3.446em;height:auto;vertical-align:-0.154em"> respectively, and we find the time of passage along this path by dividing the lengths of the two segments by the corresponding velocities and then adding;

[![Figure 3.20](../scans/reflow-figures/0271-002-01.png)](../scans/reflow-figures/0271-002-01.png)

**Figure 3.20** Law of refraction.

[![Original typesetting on page 246, passage 3](../../scans/p0271/b003.png)](../../scans/p0271/b003.png)

By differentiation, we obtain

[![Original typesetting on page 246, passage 4](../../scans/p0271/b004.png)](../../scans/p0271/b004.png)

<img class="inline-scan" src="../../scans/p0271/i009.png" alt="Original inline notation, page 246" width="20" height="29" style="width:0.276em;height:auto;vertical-align:0.207em"> While the preceding examples can be treated also by elementary geometry. this one is not easily disposed of without calculus.

<a id="page-272"></a>

## Page 247

[Original page](../../scans/p0272.png)

As we readily see from Fig. <img class="inline-scan" src="../scans/reflow-bands/p0272/b001-0.png" alt="Printed notation, page 247" width="165" height="76" style="width:1.960em;height:auto;vertical-align:-0.170em"> the equation <img class="inline-scan" src="../scans/reflow-bands/p0272/b001-1.png" alt="Printed notation, page 247" width="363" height="84" style="width:4.313em;height:auto;vertical-align:-0.206em"> that is, the equation

[![Original typesetting on page 247, passage 2](../../scans/p0272/b002.png)](../../scans/p0272/b002.png)

The reader should verify the fact that there is only <i>one</i> point which satisfies this condition and that this point actually yields the required least value.

[![Figure 3.21](../scans/reflow-figures/0272-003-01.png)](../scans/reflow-figures/0272-003-01.png)

**Figure 3.21** Point on ellipse having the least distance from a point on the major axis.

The physical meaning of our example is again given by the optical principle of least time. A ray of light traveling between two points describes the path of shortest time. If <img class="inline-scan" src="../scans/reflow-inline/p0272/i002-1.png" alt="Original inline notation, page 247" width="61" height="78" style="width:0.725em;height:auto;vertical-align:-0.214em"> and <img class="inline-scan" src="../scans/reflow-inline/p0272/i002-3.png" alt="Original inline notation, page 247" width="61" height="78" style="width:0.725em;height:auto;vertical-align:-0.214em"> are the velocities of light on either side of the boundary of two optical media, the path of the light will be that given by our result, which is a form of *Snell's law* <img class="inline-scan" src="../scans/p0272/i003.png" alt="Original inline notation, page 247" width="83" height="77" style="width:0.986em;height:auto;vertical-align:-0.238em">

<em>refraction.</em>

[![Original typesetting, page 247](../scans/reflow-bands/p0272/b004-0.png)](../scans/reflow-bands/p0272/b004-0.png)

point on its major axis (Fig. <img class="inline-scan" src="../../scans/p0272/i004.png" alt="Original inline notation, page 247" width="187" height="77" style="width:2.222em;height:auto;vertical-align:-0.202em">

Taking the ellipse in the form

[![Original typesetting on page 247, passage 5](../../scans/p0272/b005.png)](../../scans/p0272/b005.png)

<a id="page-273"></a>

## Page 248

[Original page](../../scans/p0273.png)

and the given point on the major axis as <img class="inline-scan" src="../../scans/p0273/i001.png" alt="Original inline notation, page 248" width="195" height="88" style="width:2.340em;height:auto;vertical-align:-0.324em"> we find for the distance of any point <img class="inline-scan" src="../../scans/p0273/i002.png" alt="Original inline notation, page 248" width="178" height="78" style="width:2.136em;height:auto;vertical-align:-0.204em"> on the ellipse from the" point <img class="inline-scan" src="../../scans/p0273/i003.png" alt="Original inline notation, page 248" width="194" height="78" style="width:2.328em;height:auto;vertical-align:-0.240em"> the expression

[![Original typesetting on page 248, passage 1](../../scans/p0273/b001.png)](../../scans/p0273/b001.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0273/i004-2.png" alt="Original inline notation, page 248" width="463" height="77" style="width:5.556em;height:auto;vertical-align:-0.168em"> The function <img class="inline-scan" src="../../scans/p0273/i005.png" alt="Original inline notation, page 248" width="347" height="79" style="width:4.164em;height:auto;vertical-align:-0.216em"> is convex <img class="inline-scan" src="../scans/reflow-inline/p0273/i006-1.png" alt="Original inline notation, page 248" width="324" height="87" style="width:3.888em;height:auto;vertical-align:-0.300em"> It has a minimum for the same <img class="inline-scan" src="../scans/p0273/i007.png" alt="Original inline notation, page 248" width="216" height="63" style="width:2.592em;height:auto;vertical-align:-0.048em"> itself. The only critical point of <i>f</i>

[![Original typesetting on page 248, passage 2](../../scans/p0273/b002.png)](../../scans/p0273/b002.png)

the minimum point; if not, the minimum of <img class="inline-scan" src="../../scans/p0273/i009.png" alt="Original inline notation, page 248" width="46" height="62" style="width:0.552em;height:auto;vertical-align:-0.024em"> corresponds to the end point of the major axis closest to <img class="inline-scan" src="../../scans/p0273/i010.png" alt="Original inline notation, page 248" width="53" height="42" style="width:0.636em;height:auto;vertical-align:-0.024em"> We find accordingly for the minimum distance the values

[![Original typesetting on page 248, passage 3](../../scans/p0273/b003.png)](../../scans/p0273/b003.png)

### ∗ 3.7 The Order of Magnitude of Functions {#chapter-03-s8}

Differences in the behavior of functions for large values of the argument, lead to the notion of the *order of magnitude.* Because of its great importance, this matter deserves a brief discussion here even though it is not directly connected with the idea of the integral or of the derivative.

<img class="inline-scan" src="../../scans/p0273/i011.png" alt="Original inline notation, page 248" width="60" height="41" style="width:0.742em;height:auto;vertical-align:-0.012em"> *The Concept of Order of Magnitude. The Simplest Cases*

If the variable <img class="inline-scan" src="../scans/reflow-bands/p0273/b006-0.png" alt="Printed notation, page 248" width="43" height="41" style="width:0.516em;height:auto;vertical-align:-0.004em"> increases beyond all bounds, then, for <img class="inline-scan" src="../scans/reflow-bands/p0273/b006-1.png" alt="Printed notation, page 248" width="229" height="73" style="width:2.748em;height:auto;vertical-align:-0.184em"> the functions <img class="inline-scan" src="../scans/reflow-inline/p0273/i012-2.png" alt="Original printed text, page 248" width="602" height="85" style="width:7.224em;height:auto;vertical-align:-0.276em"> also increase beyond all bounds. They increase, however, in essentially different ways. For example, the function <img class="inline-scan" src="../scans/reflow-inline/p0273/i015-2.png" alt="Original inline notation, page 248" width="68" height="63" style="width:0.816em;height:auto;vertical-align:-0.024em"> becomes "infinite to a higher order" than <img class="inline-scan" src="../../scans/p0273/i016.png" alt="Original inline notation, page 248" width="96" height="73" style="width:1.152em;height:auto;vertical-align:-0.156em"> by this we mean: as <img class="inline-scan" src="../../scans/p0273/i017.png" alt="Original inline notation, page 248" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.036em"> increases, the quotient <img class="inline-scan" src="../../scans/p0273/i018.png" alt="Original inline notation, page 248" width="161" height="82" style="width:1.932em;height:auto;vertical-align:-0.216em"> itself increases beyond all bounds. Similarly, the function <img class="inline-scan" src="../../scans/p0273/i019.png" alt="Original inline notation, page 248" width="67" height="52" style="width:0.804em;height:auto;vertical-align:0.036em"> becomes infinite to a higher order than <img class="inline-scan" src="../scans/reflow-bands/p0273/b007-0.png" alt="Printed notation, page 248" width="586" height="85" style="width:7.032em;height:auto;vertical-align:-0.221em"> etc.

Quite generally, we shall say of two functions <i>f</i>(<i>x</i>) and <i>g</i>(<i>x</i>), whose absolute values increase with <img class="inline-scan" src="../../scans/p0273/i021.png" alt="Original inline notation, page 248" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> beyond all bounds, that <i>f</i>(<i>x</i>) <i>becomes</i> <i>infinite of</i> <i>a</i> <i>higher</i> <i>order than</i> <i>g</i>(<i>x</i>) if for <img class="inline-scan" src="../scans/reflow-inline/p0273/i025-2.png" alt="Original printed text, page 248" width="243" height="61" style="width:2.916em;height:auto;vertical-align:0.000em"> the quotient <img class="inline-scan" src="../scans/reflow-inline/p0273/i026-2.png" alt="Original printed text, page 248" width="345" height="87" style="width:4.140em;height:auto;vertical-align:-0.276em"> increases beyond all bounds; we shall say <img class="inline-scan" src="../../scans/p0273/i027.png" alt="Original inline notation, page 248" width="289" height="78" style="width:3.468em;height:auto;vertical-align:-0.192em"> becomes infinite <img class="inline-scan" src="../../scans/p0273/i028.png" alt="Original inline notation, page 248" width="130" height="61" style="width:1.560em;height:auto;vertical-align:0.012em"> lower order than <img class="inline-scan" src="../../scans/p0273/i029.png" alt="Original inline notation, page 248" width="140" height="83" style="width:1.680em;height:auto;vertical-align:-0.252em"> if the quotient <img class="inline-scan" src="../../scans/p0273/i030.png" alt="Original inline notation, page 248" width="343" height="86" style="width:4.116em;height:auto;vertical-align:-0.252em"> tends to zero as <img class="inline-scan" src="../../scans/p0273/i031.png" alt="Original inline notation, page 248" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.060em"> increases; and we shall say that the two functions become infinite of the same order of magnitude if as <img class="inline-scan" src="../../scans/p0273/i032.png" alt="Original inline notation, page 248" width="40" height="38" style="width:0.480em;height:auto;vertical-align:0.036em"> increases, the quotient <img class="inline-scan" src="../../scans/p0273/i033.png" alt="Original inline notation, page 248" width="347" height="87" style="width:4.164em;height:auto;vertical-align:-0.264em">

<a id="page-274"></a>

## Page 249

[Original page](../../scans/p0274.png)

possesses a limit different from zero or at least remains between two fixed positive bounds. For example, the function <img class="inline-scan" src="../scans/reflow-bands/p0274/b001-0.png" alt="Printed notation, page 249" width="601" height="72" style="width:7.359em;height:auto;vertical-align:-0.126em"> <i>f</i>(<i>x</i>), where <img class="inline-scan" src="../scans/reflow-inline/p0274/i001-3.png" alt="Original inline notation, page 249" width="226" height="80" style="width:2.767em;height:auto;vertical-align:-0.220em"> will be of the same order of magnitude as the function <img class="inline-scan" src="../scans/reflow-bands/p0274/b002-0.png" alt="Printed notation, page 249" width="363" height="85" style="width:4.445em;height:auto;vertical-align:-0.261em"> for the quotient <img class="inline-scan" src="../scans/reflow-bands/p0274/b002-1.png" alt="Printed notation, page 249" width="1184" height="89" style="width:14.498em;height:auto;vertical-align:-0.273em"> has the limit <img class="inline-scan" src="../scans/reflow-bands/p0274/b002-2.png" alt="Printed notation, page 249" width="468" height="77" style="width:5.731em;height:auto;vertical-align:-0.188em"> on the other hand the function <img class="inline-scan" src="../scans/reflow-bands/p0274/b002-3.png" alt="Printed notation, page 249" width="394" height="73" style="width:4.824em;height:auto;vertical-align:-0.126em"> becomes infinite of a higher order of magnitude than the function <img class="inline-scan" src="../../scans/p0274/i002.png" alt="Original inline notation, page 249" width="418" height="72" style="width:5.118em;height:auto;vertical-align:-0.110em">

A sum of two <img class="inline-scan" src="../scans/reflow-bands/p0274/b003-0.png" alt="Printed notation, page 249" width="1204" height="86" style="width:14.721em;height:auto;vertical-align:-0.286em"> is of higher order of magnitude than <img class="inline-scan" src="../../scans/p0274/i003.png" alt="Original inline notation, page 249" width="163" height="84" style="width:1.996em;height:auto;vertical-align:-0.257em"> has the same order of magnitude as <i>f</i>(<i>x</i>). For

[![Original typesetting, page 249](../scans/reflow-bands/p0274/b004-0.png)](../scans/reflow-bands/p0274/b004-0.png)

sion tends to one as <img class="inline-scan" src="../scans/reflow-bands/p0274/b004-1.png" alt="Printed notation, page 249" width="44" height="40" style="width:0.539em;height:auto;vertical-align:0.021em"> increases.

<img class="inline-scan" src="../../scans/p0274/i006.png" alt="Original inline notation, page 249" width="59" height="60" style="width:0.701em;height:auto;vertical-align:-0.024em"> *The Order of Magnitude of the Exponential*

*Function and* <img class="inline-scan" src="../scans/p0274/i007.png" alt="Original inline notation, page 249" width="83" height="77" style="width:0.986em;height:auto;vertical-align:-0.214em"> *the Logarithm*

We might be tempted to measure the order of magnitude <img class="inline-scan" src="../scans/p0274/i008.png" alt="Original inline notation, page 249" width="415" height="63" style="width:5.082em;height:auto;vertical-align:-0.024em"> by a scale, assigning to the quantity <img class="inline-scan" src="../../scans/p0274/i009.png" alt="Original inline notation, page 249" width="41" height="38" style="width:0.502em;height:auto;vertical-align:0.037em"> the order of magnitude one and to the power <img class="inline-scan" src="../../scans/p0274/i010.png" alt="Original inline notation, page 249" width="364" height="77" style="width:4.457em;height:auto;vertical-align:-0.208em"> the order of magnitude <img class="inline-scan" src="../../scans/p0274/i011.png" alt="Original inline notation, page 249" width="60" height="40" style="width:0.735em;height:auto;vertical-align:-0.024em"> A polynomial of the <img class="inline-scan" src="../../scans/p0274/i012.png" alt="Original inline notation, page 249" width="112" height="60" style="width:1.371em;height:auto;vertical-align:-0.012em"> degree then obviously would have the order of magnitude <img class="inline-scan" src="../scans/p0274/i013.png" alt="Original inline notation, page 249" width="173" height="56" style="width:2.118em;height:auto;vertical-align:-0.159em"> rational function, the degree of whose numerator is higher by <i>h</i> than that of the denominator, would have the order of magnitude <img class="inline-scan" src="../../scans/p0274/i015.png" alt="Original inline notation, page 249" width="59" height="63" style="width:0.722em;height:auto;vertical-align:-0.012em">

It turns out, however, that any attempt to describe the order of magnitude of arbitrary functions by the foregoing scale must fail. For there are functions that become infinite of higher order than the power <img class="inline-scan" src="../scans/reflow-inline/p0274/i016-2.png" alt="Original inline notation, page 249" width="69" height="83" style="width:0.845em;height:auto;vertical-align:-0.294em"> of <i>x</i>, no matter how large <img class="inline-scan" src="../../scans/p0274/i017.png" alt="Original inline notation, page 249" width="41" height="39" style="width:0.502em;height:auto;vertical-align:-0.012em"> is chosen; again, there are functions which become infinite of lower order than the power <img class="inline-scan" src="../../scans/p0274/i018.png" alt="Original inline notation, page 249" width="89" height="70" style="width:1.090em;height:auto;vertical-align:-0.171em"> no matter how small the positive number <img class="inline-scan" src="../../scans/p0274/i019.png" alt="Original inline notation, page 249" width="42" height="39" style="width:0.514em;height:auto;vertical-align:-0.024em"> is chosen. These functions therefore will not fit in our scale.

Without entering into a detailed theory we state the following theorem.

<b>Theorem.</b> <i>If a is</i> *an arbitrary number greater than one, then the* <em>quotient</em> <img class="inline-scan" src="../scans/reflow-bands/p0274/b006-0.png" alt="Printed notation, page 249" width="138" height="85" style="width:1.762em;height:auto;vertical-align:-0.273em"> <em>tends</em> <img class="inline-scan" src="../scans/reflow-bands/p0274/b006-1.png" alt="Printed notation, page 249" width="65" height="51" style="width:0.830em;height:auto;vertical-align:-0.044em"> <em>infinity</em> <img class="inline-scan" src="../scans/reflow-bands/p0274/b006-2.png" alt="Printed notation, page 249" width="140" height="44" style="width:1.787em;height:auto;vertical-align:-0.031em"> <em>increases.</em>

[![Original typesetting, page 249](../scans/reflow-bands/p0274/b006-3.png)](../scans/reflow-bands/p0274/b006-3.png)

it is obviously sufficient to show that <img class="inline-scan" src="../../scans/p0274/i021.png" alt="Original inline notation, page 249" width="140" height="84" style="width:1.714em;height:auto;vertical-align:-0.245em"> increases beyond all bounds if <img class="inline-scan" src="../scans/reflow-bands/p0274/b007-0.png" alt="Printed notation, page 249" width="44" height="41" style="width:0.539em;height:auto;vertical-align:-0.017em"> tends to <img class="inline-scan" src="../scans/reflow-bands/p0274/b007-1.png" alt="Printed notation, page 249" width="172" height="64" style="width:2.106em;height:auto;vertical-align:-0.140em"> For this purpose we consider the derivative

[![Original typesetting, page 249](../scans/reflow-bands/p0274/b007-2.png)](../scans/reflow-bands/p0274/b007-2.png)

<a id="page-275"></a>

## Page 250

[Original page](../../scans/p0275.png)

and notice that for <img class="inline-scan" src="../scans/reflow-inline/p0275/i002-2.png" alt="Original printed text, page 250" width="569" height="88" style="width:6.629em;height:auto;vertical-align:-0.256em"> this is not less than the positive number <img class="inline-scan" src="../scans/reflow-inline/p0275/i005-2.png" alt="Original printed text, page 250" width="256" height="85" style="width:2.982em;height:auto;vertical-align:-0.256em"> Hence it follows that for <img class="inline-scan" src="../scans/reflow-inline/p0275/i007-2.png" alt="Original printed text, page 250" width="203" height="77" style="width:2.365em;height:auto;vertical-align:-0.186em">

[![Original typesetting on page 250, passage 1](../../scans/p0275/b001.png)](../../scans/p0275/b001.png)

and the right-hand side becomes infinite for <img class="inline-scan" src="../../scans/p0275/i008.png" alt="Original inline notation, page 250" width="266" height="45" style="width:3.099em;height:auto;vertical-align:-0.035em">

We give a second proof of this important theorem: <img class="inline-scan" src="../scans/reflow-inline/p0275/i011-2.png" alt="Original printed text, page 250" width="399" height="111" style="width:4.648em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/reflow-bands/p0275/b002-0.png" alt="Printed notation, page 250" width="396" height="77" style="width:4.614em;height:auto;vertical-align:-0.144em"> we have <img class="inline-scan" src="../scans/reflow-bands/p0275/b002-1.png" alt="Printed notation, page 250" width="872" height="74" style="width:10.159em;height:auto;vertical-align:-0.120em"> be the integer such that <img class="inline-scan" src="../scans/reflow-bands/p0275/b002-2.png" alt="Printed notation, page 250" width="571" height="77" style="width:6.652em;height:auto;vertical-align:-0.155em"> we may take <img class="inline-scan" src="../scans/reflow-bands/p0275/b002-3.png" alt="Printed notation, page 250" width="229" height="76" style="width:2.668em;height:auto;vertical-align:-0.155em"> so that <img class="inline-scan" src="../scans/reflow-bands/p0275/b002-4.png" alt="Printed notation, page 250" width="228" height="77" style="width:2.656em;height:auto;vertical-align:-0.179em"> Applying the lemma of <img class="inline-scan" src="../scans/reflow-inline/p0275/i012-2.png" alt="Original printed text, page 250" width="196" height="86" style="width:2.284em;height:auto;vertical-align:-0.280em"> we have

[![Original typesetting on page 250, passage 3](../../scans/p0275/b003.png)](../../scans/p0275/b003.png)

so that

[![Original typesetting on page 250, passage 4](../../scans/p0275/b004.png)](../../scans/p0275/b004.png)

and therefore tends to infinity with <img class="inline-scan" src="../../scans/p0275/i013.png" alt="Original inline notation, page 250" width="59" height="43" style="width:0.687em;height:auto;vertical-align:-0.035em">

From the fact just proved many others follow. For example: for every positive index <img class="inline-scan" src="../scans/reflow-bands/p0275/b005-0.png" alt="Printed notation, page 250" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.016em"> and every number <img class="inline-scan" src="../scans/reflow-bands/p0275/b005-1.png" alt="Printed notation, page 250" width="200" height="71" style="width:2.330em;height:auto;vertical-align:-0.121em"> the quotient <img class="inline-scan" src="../scans/reflow-bands/p0275/b005-2.png" alt="Printed notation, page 250" width="166" height="84" style="width:1.934em;height:auto;vertical-align:-0.238em"> tends to infinity as <img class="inline-scan" src="../../scans/p0275/i014.png" alt="Original inline notation, page 250" width="43" height="38" style="width:0.501em;height:auto;vertical-align:0.023em"> increases; that is,

[![Original typesetting on page 250, passage 6](../../scans/p0275/b006.png)](../../scans/p0275/b006.png)

*of magnitude than any power of* <img class="inline-scan" src="../../scans/p0275/i015.png" alt="Original inline notation, page 250" width="57" height="43" style="width:0.698em;height:auto;vertical-align:-0.037em">

[![Original typesetting on page 250, passage 7](../../scans/p0275/b007.png)](../../scans/p0275/b007.png)

For the proof we need show only that the <img class="inline-scan" src="../scans/p0275/i016.png" alt="Original inline notation, page 250" width="113" height="61" style="width:1.317em;height:auto;vertical-align:-0.012em"> root of the expression, that is,

[![Original typesetting on page 250, passage 8](../../scans/p0275/b008.png)](../../scans/p0275/b008.png)

tends to infinity. This, however, follows immediately from the preceding theorem when <img class="inline-scan" src="../../scans/p0275/i017.png" alt="Original inline notation, page 250" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> is replaced by <img class="inline-scan" src="../../scans/p0275/i018.png" alt="Original inline notation, page 250" width="298" height="83" style="width:3.472em;height:auto;vertical-align:-0.210em">

In a similar fashion we prove the following theorem. For every positive value of <img class="inline-scan" src="../../scans/p0275/i019.png" alt="Original inline notation, page 250" width="42" height="38" style="width:0.489em;height:auto;vertical-align:-0.012em"> the quotient <img class="inline-scan" src="../../scans/p0275/i020.png" alt="Original inline notation, page 250" width="321" height="88" style="width:3.740em;height:auto;vertical-align:-0.268em"> tends to zero for <img class="inline-scan" src="../../scans/p0275/i021.png" alt="Original inline notation, page 250" width="277" height="55" style="width:3.227em;height:auto;vertical-align:-0.140em"> that is

[![Original typesetting on page 250, passage 9](../../scans/p0275/b009.png)](../../scans/p0275/b009.png)

*magnitude than any arbitrarily small positive power of* <img class="inline-scan" src="../../scans/p0275/i022.png" alt="Original inline notation, page 250" width="59" height="42" style="width:0.722em;height:auto;vertical-align:0.000em">

[![Original typesetting on page 250, passage 10](../../scans/p0275/b010.png)](../../scans/p0275/b010.png)

our quotient is transformed into <img class="inline-scan" src="../../scans/p0275/i023.png" alt="Original inline notation, page 250" width="178" height="83" style="width:2.074em;height:auto;vertical-align:-0.210em"> We then put <img class="inline-scan" src="../scans/reflow-inline/p0275/i024-1.png" alt="Original inline notation, page 250" width="259" height="73" style="width:3.017em;height:auto;vertical-align:-0.128em"> then

<a id="page-276"></a>

## Page 251

[Original page](../../scans/p0276.png)

<img class="inline-scan" src="../../scans/p0276/i001.png" alt="Original inline notation, page 251" width="227" height="74" style="width:2.645em;height:auto;vertical-align:-0.140em"> and our quotient <img class="inline-scan" src="../../scans/p0276/i002.png" alt="Original inline notation, page 251" width="137" height="82" style="width:1.596em;height:auto;vertical-align:-0.210em"> approaches zero as <img class="inline-scan" src="../../scans/p0276/i003.png" alt="Original inline notation, page 251" width="43" height="58" style="width:0.501em;height:auto;vertical-align:-0.186em"> tends to infinity. Since <i>y</i> approaches infinity as <img class="inline-scan" src="../../scans/p0276/i005.png" alt="Original inline notation, page 251" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.000em"> does, our theorem is proved.!

On the basis of these results we can construct functions of an order of magnitude far higher than that of the exponential function and other functions of an order of magnitude far lower than that of the logarithm. For example, the function <img class="inline-scan" src="../../scans/p0276/i006.png" alt="Original inline notation, page 251" width="127" height="69" style="width:1.480em;height:auto;vertical-align:-0.012em"> is of a higher order than the exponential function, and the function <img class="inline-scan" src="../../scans/p0276/i007.png" alt="Original inline notation, page 251" width="304" height="83" style="width:3.542em;height:auto;vertical-align:-0.268em"> is of a lower order than the logarithm; moreover we can iterate these processes as often as we like, piling up the symbols <i>e</i> or log to any extent we please.

All the functions <img class="inline-scan" src="../scans/reflow-bands/p0276/b001-0.png" alt="Printed notation, page 251" width="1266" height="90" style="width:14.750em;height:auto;vertical-align:-0.284em"> etc., eventually become arbitrarily large for sufficiently large <img class="inline-scan" src="../../scans/p0276/i009.png" alt="Original inline notation, page 251" width="62" height="55" style="width:0.722em;height:auto;vertical-align:-0.151em"> but with increasing slowness. Taking, for example, for <img class="inline-scan" src="../../scans/p0276/i010.png" alt="Original inline notation, page 251" width="41" height="40" style="width:0.478em;height:auto;vertical-align:0.012em"> the tremendous number <img class="inline-scan" src="../../scans/p0276/i011.png" alt="Original inline notation, page 251" width="330" height="63" style="width:3.845em;height:auto;vertical-align:-0.023em"> we find that <img class="inline-scan" src="../../scans/p0276/i012.png" alt="Original inline notation, page 251" width="175" height="83" style="width:2.039em;height:auto;vertical-align:-0.268em"> is about 230, whereas <img class="inline-scan" src="../scans/reflow-inline/p0276/i013-3.png" alt="Original inline notation, page 251" width="356" height="85" style="width:4.147em;height:auto;vertical-align:-0.268em"> is only about <img class="inline-scan" src="../../scans/p0276/i014.png" alt="Original inline notation, page 251" width="124" height="62" style="width:1.445em;height:auto;vertical-align:-0.023em">

<img class="inline-scan" src="../scans/reflow-bands/p0276/b002-0.png" alt="Printed notation, page 251" width="58" height="44" style="width:0.682em;height:auto;vertical-align:-0.028em"> <em>General Remarks</em>

These considerations show that it is not possible to assign to all functions definite numbers as orders of magnitude so that of two functions the one with the higher order of magnitude has a higher number. If, for example, the function <img class="inline-scan" src="../../scans/p0276/i015.png" alt="Original inline notation, page 251" width="42" height="40" style="width:0.489em;height:auto;vertical-align:0.012em"> is of the order of magnitude one and the function <img class="inline-scan" src="../scans/reflow-bands/p0276/b003-0.png" alt="Printed notation, page 251" width="139" height="61" style="width:1.619em;height:auto;vertical-align:-0.005em"> of the order of magnitude <img class="inline-scan" src="../scans/reflow-bands/p0276/b003-1.png" alt="Printed notation, page 251" width="219" height="75" style="width:2.551em;height:auto;vertical-align:-0.191em"> then the function <img class="inline-scan" src="../scans/reflow-inline/p0276/i016-2.png" alt="Original inline notation, page 251" width="236" height="83" style="width:2.750em;height:auto;vertical-align:-0.280em"> must be of an order of magnitude that is greater than one and less than <img class="inline-scan" src="../scans/reflow-bands/p0276/b004-0.png" alt="Printed notation, page 251" width="198" height="70" style="width:2.307em;height:auto;vertical-align:-0.121em"> no matter how small <img class="inline-scan" src="../scans/reflow-bands/p0276/b004-1.png" alt="Printed notation, page 251" width="32" height="37" style="width:0.373em;height:auto;vertical-align:-0.005em"> is chosen. But there is no such number.

In addition, it is easy to see that functions need not possess a clearly defined relative order of magnitude at all. For example, the function <img class="inline-scan" src="../scans/reflow-bands/p0276/b005-0.png" alt="Printed notation, page 251" width="1268" height="85" style="width:14.773em;height:auto;vertical-align:-0.249em"> approaches no definite limits as <img class="inline-scan" src="../scans/reflow-bands/p0276/b005-1.png" alt="Printed notation, page 251" width="45" height="42" style="width:0.524em;height:auto;vertical-align:0.007em"> increases; on the contrary, for <img class="inline-scan" src="../scans/reflow-inline/p0276/i017-1.png" alt="Original inline notation, page 251" width="259" height="78" style="width:3.018em;height:auto;vertical-align:-0.198em"> (where <i>n</i> is an integer) the value is <img class="inline-scan" src="../scans/reflow-bands/p0276/b006-0.png" alt="Printed notation, page 251" width="173" height="85" style="width:2.016em;height:auto;vertical-align:-0.203em"> whereas for <img class="inline-scan" src="../scans/reflow-bands/p0276/b006-1.png" alt="Printed notation, page 251" width="482" height="81" style="width:5.616em;height:auto;vertical-align:-0.168em"> it is <img class="inline-scan" src="../scans/reflow-bands/p0276/b006-2.png" alt="Printed notation, page 251" width="1005" height="85" style="width:11.709em;height:auto;vertical-align:-0.180em"> Although the numerator and denominator both become infinite, the quotient neither remains between positive bounds nor tends to zero nor tends to infinity. The numerator, therefore, is neither of the same order as the denominator, nor of lower order nor of higher order. This apparently startling situation merely means that our definitions are not designed in such a way that we can compare every pair of functions. This is not a defect; we have no desire to compare the orders of such

[![Original typesetting on page 251, passage 7](../../scans/p0276/b007.png)](../../scans/p0276/b007.png)

if we choose <img class="inline-scan" src="../../scans/p0276/i018.png" alt="Original inline notation, page 251" width="29" height="34" style="width:0.395em;height:auto;vertical-align:-0.014em"> equal to <img class="inline-scan" src="../../scans/p0276/i019.png" alt="Original inline notation, page 251" width="36" height="33" style="width:0.491em;height:auto;vertical-align:0.027em"> and divide both members of this inequality by <img class="inline-scan" src="../../scans/p0276/i020.png" alt="Original inline notation, page 251" width="82" height="58" style="width:1.118em;height:auto;vertical-align:-0.136em"> then it follows that <img class="inline-scan" src="../scans/reflow-bands/p0276/b008-0.png" alt="Printed notation, page 251" width="765" height="76" style="width:10.432em;height:auto;vertical-align:-0.318em">

<a id="page-277"></a>

## Page 252

[Original page](../../scans/p0277.png)

functions as the numerator and denominator above; knowledge of the value of one of them gives us no useful information about the other.

<img class="inline-scan" src="../../scans/p0277/i006.png" alt="Original inline notation, page 252" width="62" height="61" style="width:0.767em;height:auto;vertical-align:-0.049em"> *The Order of Magnitude of* <img class="inline-scan" src="../../scans/p0277/i007.png" alt="Original inline notation, page 252" width="40" height="42" style="width:0.495em;height:auto;vertical-align:-0.037em"> *Function in*

*the Neighborhood of an Arbitrary Point*

Just as we may compare the behavior of functions for <img class="inline-scan" src="../../scans/p0277/i008.png" alt="Original inline notation, page 252" width="246" height="43" style="width:2.866em;height:auto;vertical-align:-0.023em"> we may also compare functions that become infinite at the finite point

[![Original typesetting on page 252, passage 1](../../scans/p0277/b001.png)](../../scans/p0277/b001.png)

first order at the point <img class="inline-scan" src="../../scans/p0277/i009.png" alt="Original inline notation, page 252" width="228" height="75" style="width:2.656em;height:auto;vertical-align:-0.163em"> and correspondingly that the function

[![Original typesetting on page 252, passage 2](../../scans/p0277/b002.png)](../../scans/p0277/b002.png)

We recognize then that the function <img class="inline-scan" src="../../scans/p0277/i010.png" alt="Original inline notation, page 252" width="223" height="71" style="width:2.598em;height:auto;vertical-align:-0.035em"> becomes for <img class="inline-scan" src="../../scans/p0277/i011.png" alt="Original inline notation, page 252" width="220" height="71" style="width:2.563em;height:auto;vertical-align:-0.175em">

[![Original typesetting on page 252, passage 3](../../scans/p0277/b003.png)](../../scans/p0277/b003.png)

order than all these powers; that is, that the limiting relations

[![Original typesetting on page 252, passage 4](../../scans/p0277/b004.png)](../../scans/p0277/b004.png)

reduce to the known theorem on <img class="inline-scan" src="../scans/reflow-inline/p0277/i012-1.png" alt="Original inline notation, page 252" width="238" height="84" style="width:2.773em;height:auto;vertical-align:-0.268em"> since

[![Original typesetting on page 252, passage 5](../../scans/p0277/b005.png)](../../scans/p0277/b005.png)

and <i>y</i> increases beyond all bounds as <i>x</i> tends <img class="inline-scan" src="../scans/reflow-inline/p0277/i014-3.png" alt="Original inline notation, page 252" width="165" height="71" style="width:1.922em;height:auto;vertical-align:-0.105em"> (The method of reducing the behavior at a point <img class="inline-scan" src="../../scans/p0277/i015.png" alt="Original inline notation, page 252" width="37" height="70" style="width:0.431em;height:auto;vertical-align:-0.105em"> to the behavior at infinity by the

[![Original typesetting on page 252, passage 6](../../scans/p0277/b006.png)](../../scans/p0277/b006.png)

<img class="inline-scan" src="../../scans/p0277/i016.png" alt="Original inline notation, page 252" width="58" height="42" style="width:0.718em;height:auto;vertical-align:-0.025em"> *The Order of Magnitude (or Smallness) of* <img class="inline-scan" src="../../scans/p0277/i017.png" alt="Original inline notation, page 252" width="40" height="41" style="width:0.495em;height:auto;vertical-align:-0.025em">

*Function Tending to Zero*

[![Original typesetting on page 252, passage 7](../../scans/p0277/b007.png)](../../scans/p0277/b007.png)

Just as we seek to describe the approach of a function to infinity by means of the concept of order of magnitude, we may also specify the way in which a function approaches zero. We say that as <img class="inline-scan" src="../scans/reflow-inline/p0277/i018-1.png" alt="Original inline notation, page 252" width="244" height="62" style="width:2.843em;height:auto;vertical-align:-0.047em"> the quantity <img class="inline-scan" src="../scans/reflow-inline/p0277/i019-2.png" alt="Original inline notation, page 252" width="101" height="87" style="width:1.177em;height:auto;vertical-align:-0.268em"> vanishes to the first order, the quantity <img class="inline-scan" src="../scans/reflow-inline/p0277/i020-1.png" alt="Original inline notation, page 252" width="131" height="75" style="width:1.526em;height:auto;vertical-align:-0.175em"> where <img class="inline-scan" src="../scans/reflow-inline/p0277/i020-3.png" alt="Original inline notation, page 252" width="41" height="75" style="width:0.478em;height:auto;vertical-align:-0.175em"> is positive, to the order <img class="inline-scan" src="../../scans/p0277/i021.png" alt="Original inline notation, page 252" width="61" height="41" style="width:0.711em;height:auto;vertical-align:-0.012em"> We find once again that the *function* <img class="inline-scan" src="../../scans/p0277/i022.png" alt="Original inline notation, page 252" width="232" height="87" style="width:2.703em;height:auto;vertical-align:-0.280em"> *vanishes to* <img class="inline-scan" src="../../scans/p0277/i023.png" alt="Original inline notation, page 252" width="41" height="42" style="width:0.507em;height:auto;vertical-align:0.000em"> *lower order than an arbitrary power* <img class="inline-scan" src="../scans/p0277/i024.png" alt="Original inline notation, page 252" width="131" height="68" style="width:1.621em;height:auto;vertical-align:-0.161em"> that is, for every positive <img class="inline-scan" src="../scans/reflow-inline/p0277/i025-2.png" alt="Original printed text, page 252" width="43" height="86" style="width:0.501em;height:auto;vertical-align:-0.280em"> the relation

[![Original typesetting, page 252](../scans/reflow-bands/p0277/b008-0.png)](../scans/reflow-bands/p0277/b008-0.png)

holds.

[![Original typesetting, page 252](../scans/reflow-bands/p0277/b008-1.png)](../scans/reflow-bands/p0277/b008-1.png)

<a id="page-278"></a>

## Page 253

[Original page](../../scans/p0278.png)

it is easy to prove the relations

[![Original typesetting on page 253, passage 1](../../scans/p0278/b001.png)](../../scans/p0278/b001.png)

which are usually expressed as follows:

<img class="inline-scan" src="../scans/reflow-bands/p0278/b002-0.png" alt="Printed notation, page 253" width="736" height="90" style="width:8.659em;height:auto;vertical-align:-0.286em"> <em>vanishes</em> <img class="inline-scan" src="../scans/reflow-bands/p0278/b002-1.png" alt="Printed notation, page 253" width="513" height="65" style="width:6.035em;height:auto;vertical-align:-0.027em"> <em>lower order than</em> <img class="inline-scan" src="../scans/reflow-bands/p0278/b002-2.png" alt="Printed notation, page 253" width="125" height="70" style="width:1.471em;height:auto;vertical-align:-0.286em"> <em>power</em> <img class="inline-scan" src="../scans/reflow-bands/p0278/b002-3.png" alt="Printed notation, page 253" width="333" height="82" style="width:3.918em;height:auto;vertical-align:-0.217em"> <em>exponential function</em> <img class="inline-scan" src="../scans/reflow-bands/p0278/b002-4.png" alt="Printed notation, page 253" width="195" height="76" style="width:2.294em;height:auto;vertical-align:-0.017em"> <em>vanishes</em> <img class="inline-scan" src="../scans/reflow-bands/p0278/b002-5.png" alt="Printed notation, page 253" width="144" height="53" style="width:1.694em;height:auto;vertical-align:-0.017em"> <em>higher order</em> *than any power of* <img class="inline-scan" src="../../scans/p0278/i001.png" alt="Original inline notation, page 253" width="61" height="42" style="width:0.718em;height:auto;vertical-align:-0.024em">

<img class="inline-scan" src="../scans/reflow-bands/p0278/b003-0.png" alt="Printed notation, page 253" width="1200" height="82" style="width:14.118em;height:auto;vertical-align:-0.228em"> <em>Orders</em> <img class="inline-scan" src="../scans/reflow-bands/p0278/b003-1.png" alt="Printed notation, page 253" width="86" height="80" style="width:1.012em;height:auto;vertical-align:-0.228em"> <em>Magnitude</em>

A convenient way to indicate that a <img class="inline-scan" src="../../scans/p0278/i002.png" alt="Original inline notation, page 253" width="450" height="82" style="width:5.400em;height:auto;vertical-align:-0.240em"> is of lower order of magnitude than a function <img class="inline-scan" src="../scans/reflow-bands/p0278/b004-0.png" alt="Printed notation, page 253" width="144" height="87" style="width:1.728em;height:auto;vertical-align:-0.293em"> is to write <img class="inline-scan" src="../scans/reflow-bands/p0278/b004-1.png" alt="Printed notation, page 253" width="329" height="89" style="width:3.948em;height:auto;vertical-align:-0.293em"> This symbolic equation signifies only that the <img class="inline-scan" src="../../scans/p0278/i003.png" alt="Original inline notation, page 253" width="414" height="86" style="width:4.968em;height:auto;vertical-align:-0.264em"> has the limit zero, and can be used to equal advantage for functions vanishing or becoming infinite and for arguments <img class="inline-scan" src="../../scans/p0278/i004.png" alt="Original inline notation, page 253" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.024em"> tending to infinity or approaching a value <img class="inline-scan" src="../../scans/p0278/i005.png" alt="Original inline notation, page 253" width="83" height="72" style="width:0.996em;height:auto;vertical-align:-0.132em">

We can rewrite many of the results of the previous section in this notation; for example,

[![Original typesetting on page 253, passage 5](../../scans/p0278/b005.png)](../../scans/p0278/b005.png)

This notation, introduced by <img class="inline-scan" src="../scans/p0278/i006.png" alt="Original inline notation, page 253" width="71" height="60" style="width:0.852em;height:auto;vertical-align:0.000em"> Landau, is useful for indicating the order of magnitude of the error in an approximation formula. For example,

[![Original typesetting, page 253](../scans/reflow-bands/p0278/b006-0.png)](../scans/reflow-bands/p0278/b006-0.png)

stands for the relation

[![Original typesetting on page 253, passage 7](../../scans/p0278/b007.png)](../../scans/p0278/b007.png)

<img class="inline-scan" src="../../scans/p0278/i007.png" alt="Original inline notation, page 253" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.314em"> The letter <img class="inline-scan" src="../../scans/p0278/i008.png" alt="Original inline notation, page 253" width="34" height="36" style="width:0.464em;height:auto;vertical-align:0.014em"> is chosen to suggest the word "order." Observe that the relation <img class="inline-scan" src="../scans/reflow-bands/p0278/b008-0.png" alt="Printed notation, page 253" width="744" height="75" style="width:10.145em;height:auto;vertical-align:-0.277em"> means <img class="inline-scan" src="../scans/reflow-bands/p0278/b008-1.png" alt="Printed notation, page 253" width="441" height="75" style="width:6.014em;height:auto;vertical-align:-0.277em"> of higher order.

<a id="page-279"></a>

## Page 254

[Original page](../../scans/p0279.png)

Similarly, the relation between increment and differential of a function <img class="inline-scan" src="../scans/p0279/i001.png" alt="Original inline notation, page 254" width="280" height="78" style="width:3.262em;height:auto;vertical-align:-0.186em"> has a derivative at the point <img class="inline-scan" src="../../scans/p0279/i002.png" alt="Original inline notation, page 254" width="42" height="39" style="width:0.489em;height:auto;vertical-align:0.023em"> can be written in the form

[![Original typesetting, page 254](../scans/reflow-bands/p0279/b001-0.png)](../scans/reflow-bands/p0279/b001-0.png)

Equally useful is the symbolic notation <img class="inline-scan" src="../scans/reflow-bands/p0279/b001-1.png" alt="Printed notation, page 254" width="330" height="89" style="width:3.845em;height:auto;vertical-align:-0.296em"> to indicate that <img class="inline-scan" src="../../scans/p0279/i003.png" alt="Original inline notation, page 254" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.186em"> is *at most* of the order of magnitude <img class="inline-scan" src="../../scans/p0279/i004.png" alt="Original inline notation, page 254" width="246" height="85" style="width:2.866em;height:auto;vertical-align:-0.268em"> that is, that the quotient <img class="inline-scan" src="../../scans/p0279/i005.png" alt="Original inline notation, page 254" width="316" height="86" style="width:3.682em;height:auto;vertical-align:-0.233em"> is bounded for the values of <img class="inline-scan" src="../scans/p0279/i006.png" alt="Original inline notation, page 254" width="489" height="85" style="width:5.697em;height:auto;vertical-align:-0.256em"> Use of the symbol <img class="inline-scan" src="../scans/reflow-bands/p0279/b002-0.png" alt="Printed notation, page 254" width="58" height="63" style="width:0.676em;height:auto;vertical-align:-0.016em"> is again very flexible. Thus the phrase <img class="inline-scan" src="../scans/reflow-bands/p0279/b002-1.png" alt="Printed notation, page 254" width="796" height="89" style="width:9.274em;height:auto;vertical-align:-0.284em"> means that the <img class="inline-scan" src="../../scans/p0279/i007.png" alt="Original inline notation, page 254" width="417" height="88" style="width:4.858em;height:auto;vertical-align:-0.268em"> is bounded for all sufficiently large <img class="inline-scan" src="../scans/p0279/i008.png" alt="Original inline notation, page 254" width="233" height="63" style="width:2.715em;height:auto;vertical-align:-0.047em">

[![Original typesetting, page 254](../scans/reflow-bands/p0279/b003-0.png)](../scans/reflow-bands/p0279/b003-0.png)

Similarly, <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-1.png" alt="Printed notation, page 254" width="777" height="87" style="width:9.052em;height:auto;vertical-align:-0.260em"> means that <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-2.png" alt="Printed notation, page 254" width="117" height="88" style="width:1.363em;height:auto;vertical-align:-0.272em"> is bounded in a sufficiently small neighborhood of the point <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-3.png" alt="Printed notation, page 254" width="210" height="73" style="width:2.447em;height:auto;vertical-align:-0.133em"> as in

[![Original typesetting, page 254](../scans/reflow-bands/p0279/b003-4.png)](../scans/reflow-bands/p0279/b003-4.png)

More generally we can use the <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-5.png" alt="Printed notation, page 254" width="641" height="85" style="width:7.468em;height:auto;vertical-align:-0.249em"> to indicate the boundedness <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-6.png" alt="Printed notation, page 254" width="185" height="88" style="width:2.155em;height:auto;vertical-align:-0.273em"> in any domain of the <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-7.png" alt="Printed notation, page 254" width="205" height="66" style="width:2.388em;height:auto;vertical-align:-0.040em"> without requiring <img class="inline-scan" src="../scans/reflow-bands/p0279/b003-8.png" alt="Printed notation, page 254" width="43" height="41" style="width:0.501em;height:auto;vertical-align:-0.005em"> to approach a limit. Thus

[![Original typesetting on page 254, passage 4](../../scans/p0279/b004.png)](../../scans/p0279/b004.png)

Some of the earlier examples involving the symbol <img class="inline-scan" src="../scans/reflow-inline/p0279/i015-2.png" alt="Original printed text, page 254" width="39" height="83" style="width:0.454em;height:auto;vertical-align:-0.280em"> can now be refined to indicate a better estimate of the error with the help of the symbol <img class="inline-scan" src="../scans/reflow-bands/p0279/b005-0.png" alt="Printed notation, page 254" width="78" height="62" style="width:0.909em;height:auto;vertical-align:-0.040em"> Thus we have for a <img class="inline-scan" src="../scans/reflow-bands/p0279/b005-1.png" alt="Printed notation, page 254" width="820" height="84" style="width:9.553em;height:auto;vertical-align:-0.214em"> is defined and continuous

[![Original typesetting on page 254, passage 6](../../scans/p0279/b006.png)](../../scans/p0279/b006.png)

Other examples are

[![Original typesetting on page 254, passage 7](../../scans/p0279/b007.png)](../../scans/p0279/b007.png)

The same notations can be used for *sequences an,* letting the index <img class="inline-scan" src="../../scans/p0279/i017.png" alt="Original inline notation, page 254" width="40" height="42" style="width:0.466em;height:auto;vertical-align:0.023em"> tend to infinity. We shall meet some interesting examples of such "asymptotic" formulas with an error term of higher order in the sequel

[![Original typesetting on page 254, passage 8](../../scans/p0279/b008.png)](../../scans/p0279/b008.png)

necessarily has any limit at all. <img class="inline-scan" src="../scans/reflow-inline/p0279/i018-1.png" alt="Original printed text, page 254" width="24" height="73" style="width:0.327em;height:auto;vertical-align:-0.300em"> The proof cannot be given in this book. See A. <img class="inline-scan" src="../scans/reflow-inline/p0279/i020-2.png" alt="Original printed text, page 254" width="333" height="73" style="width:4.541em;height:auto;vertical-align:-0.273em"> <i>The</i> <i>Distribution of</i> <i>Primes,</i> <img class="inline-scan" src="../scans/reflow-inline/p0279/i022-2.png" alt="Original printed text, page 254" width="329" height="73" style="width:4.486em;height:auto;vertical-align:-0.286em"> University Press, <img class="inline-scan" src="../scans/reflow-inline/p0279/i023-2.png" alt="Original printed text, page 254" width="150" height="61" style="width:2.045em;height:auto;vertical-align:-0.136em">

<a id="page-280"></a>

## Page 255

[Original page](../../scans/p0280.png)

already mentioned in Chapter <img class="inline-scan" src="../../scans/p0280/i001.png" alt="Original inline notation, page 255" width="262" height="84" style="width:3.052em;height:auto;vertical-align:-0.280em"> states that the number <img class="inline-scan" src="../scans/reflow-inline/p0280/i002-1.png" alt="Original inline notation, page 255" width="143" height="79" style="width:1.666em;height:auto;vertical-align:-0.210em"> of primes less than <img class="inline-scan" src="../../scans/p0280/i003.png" alt="Original inline notation, page 255" width="40" height="40" style="width:0.466em;height:auto;vertical-align:0.012em"> is given approximately by <img class="inline-scan" src="../../scans/p0280/i004.png" alt="Original inline notation, page 255" width="312" height="87" style="width:3.635em;height:auto;vertical-align:-0.268em"> Here the order of magnitude of the error also has been found and we have more precisely the result

[![Original typesetting on page 255, passage 1](../../scans/p0280/b001.png)](../../scans/p0280/b001.png)

### Appendix {#chapter-03-s9}

[![Original typesetting on page 255, passage 3](../../scans/p0280/b003.png)](../../scans/p0280/b003.png)

stems from a basic dilemma: Although the fundamental concepts and procedures, such as continuity, smoothness, etc., are motivated by compelling intuitive needs, they must be made precise in order to have any logical meaning, and the resulting rigorous definitions may cover phenomena beyond those of intuitive character. Thus the rigorous concept of continuity inevitably requires a degree of abstraction not completely reflected in the naive notion of a connected curve, and the concept of differentiability is more restrictive and more abstract than the vague idea of *smoothness* of a curve suggests. Discrepancies of this sort are not avoidable and may <img class="inline-scan" src="../../scans/p0280/i005.png" alt="Original inline notation, page 255" width="107" height="55" style="width:1.247em;height:auto;vertical-align:-0.012em"> the patience and understanding of a beginner or of someone for whom logical finesse is not of primary interest. Nevertheless, we want to make the need for precision clearer to the reader by showing that, perhaps unexpectedly, precision and refinement are called for even by simple and intuitively comprehensible

[![Original typesetting on page 255, passage 4](../../scans/p0280/b004.png)](../../scans/p0280/b004.png)

### A.1 Some Special Functions {#chapter-03-s10}

As a rule such examples need not be given in terms of single analytical expressions (see Figs. <img class="inline-scan" src="../scans/reflow-bands/p0280/b006-0.png" alt="Printed notation, page 255" width="985" height="88" style="width:11.476em;height:auto;vertical-align:-0.308em"> Here, however, we wish to represent various typical discontinuities and "abnormal" or unexpected phenomena by very simple expressions constructed from the elementary functions. We begin with an example in which no discontinuity is present.

[![Original typesetting on page 255, passage 7](../../scans/p0280/b007.png)](../../scans/p0280/b007.png)

This function <img class="inline-scan" src="../scans/reflow-inline/p0280/i006-1.png" alt="Original inline notation, page 255" width="111" height="83" style="width:1.293em;height:auto;vertical-align:-0.256em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0280/i006-3.png" alt="Original inline notation, page 255" width="167" height="83" style="width:1.946em;height:auto;vertical-align:-0.256em"> is defined in the first instance only for values of <img class="inline-scan" src="../../scans/p0280/i007.png" alt="Original inline notation, page 255" width="39" height="39" style="width:0.454em;height:auto;vertical-align:0.000em"> other than zero, and obviously has the limit zero as <img class="inline-scan" src="../../scans/p0280/i008.png" alt="Original inline notation, page 255" width="226" height="61" style="width:2.633em;height:auto;vertical-align:0.000em"> For by the transformation <img class="inline-scan" src="../scans/reflow-bands/p0280/b008-0.png" alt="Printed notation, page 255" width="297" height="85" style="width:3.460em;height:auto;vertical-align:-0.237em"> our function becomes <img class="inline-scan" src="../scans/reflow-bands/p0280/b008-1.png" alt="Printed notation, page 255" width="273" height="84" style="width:3.181em;height:auto;vertical-align:-0.190em"> and

<a id="page-281"></a>

## Page 256

[Original page](../../scans/p0281.png)

[![Original typesetting, page 256](../scans/reflow-bands/p0281/b001-0.png)](../scans/reflow-bands/p0281/b001-0.png)

By the chain rule the derivative of our function for <img class="inline-scan" src="../scans/reflow-bands/p0281/b001-1.png" alt="Printed notation, page 256" width="490" height="83" style="width:5.880em;height:auto;vertical-align:-0.232em"> <img class="inline-scan" src="../scans/reflow-bands/p0281/b001-2.png" alt="Printed notation, page 256" width="1025" height="97" style="width:12.300em;height:auto;vertical-align:-0.268em"> tends to zero, this derivative also has the limit zero, as we find immediately from <img class="inline-scan" src="../scans/p0281/i001.png" alt="Original inline notation, page 256" width="243" height="83" style="width:2.916em;height:auto;vertical-align:-0.264em"> At, the point <img class="inline-scan" src="../../scans/p0281/i002.png" alt="Original inline notation, page 256" width="207" height="59" style="width:2.484em;height:auto;vertical-align:-0.012em"> itself the derivative

[![Original equation](../scans/reflow-figures/0281-002-01.png)](../scans/reflow-figures/0281-002-01.png)

can also be continuously defined as zero.

[![Figure 3.22](../scans/reflow-figures/0281-002-02.png)](../scans/reflow-figures/0281-002-02.png)

**Figure 3.22**

For the higher derivatives when *x* ≠ 0, we obviously always obtain the product of the function *e*<sup>−1/x²</sup> and a polynomial in 1/*x*, and the passage to the limit <img class="inline-scan" src="../../scans/p0281/i003.png" alt="Original inline notation, page 256" width="205" height="60" style="width:2.460em;height:auto;vertical-align:-0.024em"> always yields the limit zero. Hence all the higher derivatives vanish, like <img class="inline-scan" src="../scans/reflow-inline/p0281/i005-2.png" alt="Original printed text, page 256" width="82" height="80" style="width:0.984em;height:auto;vertical-align:-0.192em"> at the point <img class="inline-scan" src="../scans/reflow-inline/p0281/i006-2.png" alt="Original printed text, page 256" width="225" height="85" style="width:2.700em;height:auto;vertical-align:-0.276em">

Thus our function is continuous everywhere and differentiable as many times as we please, and yet at the point <img class="inline-scan" src="../scans/reflow-inline/p0281/i009-2.png" alt="Original printed text, page 256" width="206" height="84" style="width:2.472em;height:auto;vertical-align:-0.276em"> it vanishes with all its derivatives and yet does not vanish identically. We shall later realize (Appendix <img class="inline-scan" src="../scans/reflow-bands/p0281/b003-0.png" alt="Printed notation, page 256" width="95" height="64" style="width:1.140em;height:auto;vertical-align:-0.064em"> in Chapter <img class="inline-scan" src="../scans/reflow-bands/p0281/b003-1.png" alt="Printed notation, page 256" width="65" height="78" style="width:0.780em;height:auto;vertical-align:-0.220em"> how remarkable or "abnormal" this behavior is.

<img class="inline-scan" src="../scans/reflow-bands/p0281/b004-0.png" alt="Printed notation, page 256" width="236" height="63" style="width:2.777em;height:auto;vertical-align:-0.075em"> <em>Function</em> <img class="inline-scan" src="../scans/reflow-bands/p0281/b004-1.png" alt="Printed notation, page 256" width="344" height="84" style="width:4.047em;height:auto;vertical-align:-0.240em">

As easily seen, for positive values of <img class="inline-scan" src="../../scans/p0281/i011.png" alt="Original inline notation, page 256" width="40" height="38" style="width:0.480em;height:auto;vertical-align:0.036em"> this function behaves in the same way as the function just dealt with; if <img class="inline-scan" src="../../scans/p0281/i012.png" alt="Original inline notation, page 256" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> tends to zero from one side, through positive values, the function tends to zero, and the same is true of all its derivatives. If we define the value of the function at <img class="inline-scan" src="../scans/p0281/i013.png" alt="Original inline notation, page 256" width="645" height="78" style="width:7.740em;height:auto;vertical-align:-0.204em"> all the right-hand derivatives at the point <img class="inline-scan" src="../scans/reflow-inline/p0281/i014-1.png" alt="Original inline notation, page 256" width="206" height="62" style="width:2.472em;height:auto;vertical-align:0.012em"> have the value zero. It is quite another matter when <img class="inline-scan" src="../../scans/p0281/i015.png" alt="Original inline notation, page 256" width="40" height="38" style="width:0.480em;height:auto;vertical-align:0.024em"> tends to zero through negative values; for then the function and all its derivatives become infinite, and left-hand derivatives at the point <img class="inline-scan" src="../../scans/p0281/i016.png" alt="Original inline notation, page 256" width="206" height="60" style="width:2.472em;height:auto;vertical-align:0.000em"> do not exist. At

<a id="page-282"></a>

## Page 257

[Original page](../../scans/p0282.png)

the point <img class="inline-scan" src="../../scans/p0282/i001.png" alt="Original inline notation, page 257" width="227" height="73" style="width:2.645em;height:auto;vertical-align:-0.163em"> therefore, the function has a remarkable sort of discontinuity, quite unlike the infinite discontinuities of rational functions considered on pp. 36, 37 (cf. Fig. 3.23).

[![Figure 3.23](../scans/reflow-figures/0282-001-01.png)](../scans/reflow-figures/0282-001-01.png)

**Figure 3.23**

#### c. The Function *y* = tanh (1/*x*)

As already seen on <img class="inline-scan" src="../scans/p0282/i002.png" alt="Original inline notation, page 257" width="212" height="84" style="width:2.470em;height:auto;vertical-align:-0.280em"> functions with "jump" discontinuities can be obtained from simple functions by a passage to the limit. The exponential function defined on <img class="inline-scan" src="../scans/p0282/i003.png" alt="Original inline notation, page 257" width="214" height="83" style="width:2.493em;height:auto;vertical-align:-0.280em"> together with the principle of compounding of functions give us another method for constructing functions with such discontinuities from elementary functions, without any further limiting process. An example of this is the function

[![Original typesetting, page 257](../scans/reflow-bands/p0282/b002-0.png)](../scans/reflow-bands/p0282/b002-0.png)

and its behavior at the point <img class="inline-scan" src="../scans/reflow-bands/p0282/b002-1.png" alt="Printed notation, page 257" width="228" height="63" style="width:2.656em;height:auto;vertical-align:-0.039em"> The function is in the first instance not defined at this point. If we approach the point <img class="inline-scan" src="../scans/reflow-inline/p0282/i004-1.png" alt="Original inline notation, page 257" width="207" height="84" style="width:2.412em;height:auto;vertical-align:-0.268em"> through positive values of <img class="inline-scan" src="../../scans/p0282/i005.png" alt="Original inline notation, page 257" width="70" height="54" style="width:0.816em;height:auto;vertical-align:-0.163em"> we obviously obtain the limit <img class="inline-scan" src="../../scans/p0282/i006.png" alt="Original inline notation, page 257" width="60" height="72" style="width:0.699em;height:auto;vertical-align:-0.163em"> if, on the other hand, we approach the point <img class="inline-scan" src="../../scans/p0282/i007.png" alt="Original inline notation, page 257" width="207" height="60" style="width:2.412em;height:auto;vertical-align:0.000em"> through negative values, we obtain the limit <img class="inline-scan" src="../scans/reflow-inline/p0282/i008-2.png" alt="Original printed text, page 257" width="131" height="64" style="width:1.526em;height:auto;vertical-align:-0.012em"> This point <img class="inline-scan" src="../scans/reflow-inline/p0282/i009-2.png" alt="Original printed text, page 257" width="208" height="85" style="width:2.423em;height:auto;vertical-align:-0.268em"> is thus a point of jump dis- continuity; as <img class="inline-scan" src="../../scans/p0282/i012.png" alt="Original inline notation, page 257" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.035em"> increases through <img class="inline-scan" src="../../scans/p0282/i013.png" alt="Original inline notation, page 257" width="40" height="61" style="width:0.466em;height:auto;vertical-align:0.000em"> the value of the function jumps by <img class="inline-scan" src="../scans/reflow-inline/p0282/i014-1.png" alt="Original inline notation, page 257" width="175" height="85" style="width:2.039em;height:auto;vertical-align:-0.256em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0282/i014-3.png" alt="Original inline notation, page 257" width="192" height="85" style="width:2.237em;height:auto;vertical-align:-0.256em"> On the other hand, the derivative

[![Original typesetting on page 257, passage 3](../../scans/p0282/b003.png)](../../scans/p0282/b003.png)

<a id="page-283"></a>

## Page 258

[Original page](../../scans/p0283.png)

[![Figure 3.24](../scans/reflow-figures/0283-001-01.png)](../scans/reflow-figures/0283-001-01.png)

**Figure 3.24**

approaches the limit zero from both sides, as follows readily <img class="inline-scan" src="../scans/reflow-inline/p0283/i004-2.png" alt="Original printed text, page 258" width="196" height="86" style="width:2.283em;height:auto;vertical-align:-0.268em">

[![Original typesetting, page 258](../scans/reflow-bands/p0283/b002-0.png)](../scans/reflow-bands/p0283/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0283/b002-1.png" alt="Printed notation, page 258" width="236" height="64" style="width:2.832em;height:auto;vertical-align:-0.040em"> <em>Function</em> <img class="inline-scan" src="../scans/reflow-bands/p0283/b002-2.png" alt="Printed notation, page 258" width="520" height="84" style="width:6.240em;height:auto;vertical-align:-0.232em">

<img class="inline-scan" src="../../scans/p0283/i005.png" alt="Original inline notation, page 258" width="79" height="61" style="width:0.920em;height:auto;vertical-align:-0.023em"> the case of the function

[![Original typesetting on page 258, passage 3](../../scans/p0283/b003.png)](../../scans/p0283/b003.png)

the preceding discontinuity is removed by the factor <img class="inline-scan" src="../../scans/p0283/i006.png" alt="Original inline notation, page 258" width="60" height="44" style="width:0.699em;height:auto;vertical-align:-0.023em"> This function has the limit zero as <img class="inline-scan" src="../../scans/p0283/i007.png" alt="Original inline notation, page 258" width="206" height="60" style="width:2.400em;height:auto;vertical-align:0.000em"> from either side, so that we can again appropriately define <img class="inline-scan" src="../../scans/p0283/i008.png" alt="Original inline notation, page 258" width="134" height="79" style="width:1.561em;height:auto;vertical-align:-0.210em"> as equal to zero. Our function is then continuous at <img class="inline-scan" src="../../scans/p0283/i009.png" alt="Original inline notation, page 258" width="227" height="73" style="width:2.645em;height:auto;vertical-align:-0.163em"> but its first derivative

[![Original typesetting on page 258, passage 4](../../scans/p0283/b004.png)](../../scans/p0283/b004.png)

has just the same kind of discontinuity as the preceding example. The graph of the function is a curve with a corner <img class="inline-scan" src="../scans/reflow-inline/p0283/i010-1.png" alt="Original inline notation, page 258" width="109" height="84" style="width:1.270em;height:auto;vertical-align:-0.245em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0283/i010-3.png" alt="Original inline notation, page 258" width="197" height="84" style="width:2.295em;height:auto;vertical-align:-0.245em"> at the point <img class="inline-scan" src="../scans/reflow-inline/p0283/i011-2.png" alt="Original printed text, page 258" width="205" height="85" style="width:2.388em;height:auto;vertical-align:-0.280em"> the function has no actual derivative but a right-hand derivative with the value <img class="inline-scan" src="../scans/reflow-bands/p0283/b005-0.png" alt="Printed notation, page 258" width="105" height="71" style="width:1.223em;height:auto;vertical-align:-0.121em"> and a left-hand derivative with the value

[![Original typesetting, page 258](../scans/reflow-bands/p0283/b005-1.png)](../scans/reflow-bands/p0283/b005-1.png)

<a id="page-284"></a>

## Page 259

[Original page](../../scans/p0284.png)

[![Figure 3.25](../scans/reflow-figures/0284-001-01.png)](../scans/reflow-figures/0284-001-01.png)

**Figure 3.25**

#### e. The Function *y* = *x* sin (1/*x*), *y*(0) = 0

We have already seen that this function is not composed of a finite number of monotonic pieces-as we may say, it is not "sectionally" or "piecewise" monotonic-but that it is nevertheless continuous <img class="inline-scan" src="../../scans/p0284/i001.png" alt="Original inline notation, page 259" width="206" height="89" style="width:2.448em;height:auto;vertical-align:-0.297em"> and Fig. <img class="inline-scan" src="../../scans/p0284/i002.png" alt="Original inline notation, page 259" width="182" height="78" style="width:2.162em;height:auto;vertical-align:-0.190em"> Its first derivative

[![Original typesetting on page 259, passage 2](../../scans/p0284/b002.png)](../../scans/p0284/b002.png)

on the contrary, has a discontinuity at <img class="inline-scan" src="../../scans/p0284/i003.png" alt="Original inline notation, page 259" width="237" height="73" style="width:2.816em;height:auto;vertical-align:-0.166em"> for as <img class="inline-scan" src="../../scans/p0284/i004.png" alt="Original inline notation, page 259" width="41" height="39" style="width:0.487em;height:auto;vertical-align:0.024em"> tends to zero this derivative oscillates continually between bounding curves, one

[![Original typesetting on page 259, passage 3](../../scans/p0284/b003.png)](../../scans/p0284/b003.png)

forward between 1 and <img class="inline-scan" src="../scans/reflow-inline/p0284/i005-3.png" alt="Original inline notation, page 259" width="103" height="62" style="width:1.224em;height:auto;vertical-align:0.000em"> an infinite number of times as <img class="inline-scan" src="../scans/reflow-inline/p0284/i006-1.png" alt="Original inline notation, page 259" width="225" height="75" style="width:2.673em;height:auto;vertical-align:-0.154em"> the function possesses neither a right-hand derivative nor a left-hand derivative at <img class="inline-scan" src="../scans/reflow-bands/p0284/b004-0.png" alt="Printed notation, page 259" width="228" height="63" style="width:2.687em;height:auto;vertical-align:-0.017em">

### A.2 Remarks on the Differentiability of Functions {#chapter-03-s11}

The derivative of a function which is continuous and has a derivative

[![Original typesetting on page 259, passage 5](../../scans/p0284/b005.png)](../../scans/p0284/b005.png)

at every point of an interval need not be continuous.

As a simple example we consider the function given by

[![Original typesetting on page 259, passage 6](../../scans/p0284/b006.png)](../../scans/p0284/b006.png)

<a id="page-285"></a>

## Page 260

[Original page](../../scans/p0285.png)

This function is defined and continuous everywhere. For all values of <img class="inline-scan" src="../../scans/p0285/i001.png" alt="Original inline notation, page 260" width="44" height="40" style="width:0.513em;height:auto;vertical-align:0.058em"> different from zero the derivative is given by the expression

[![Original typesetting on page 260, passage 1](../../scans/p0285/b001.png)](../../scans/p0285/b001.png)

When <i>x</i> tends to zero, <img class="inline-scan" src="../../scans/p0285/i003.png" alt="Original inline notation, page 260" width="172" height="81" style="width:2.004em;height:auto;vertical-align:-0.210em"> has no limit. If, on the other hand, we form the difference quotient [*f*(*h*) − *f*(0)]/*h* = (*h*² sin (1/*h*))/*h* = *h* sin (1/*h*), we see at once that this tends to zero as <img class="inline-scan" src="../../scans/p0285/i004.png" alt="Original inline notation, page 260" width="39" height="65" style="width:0.454em;height:auto;vertical-align:-0.023em"> does. The derivative therefore exists for <img class="inline-scan" src="../scans/reflow-inline/p0285/i005-2.png" alt="Original printed text, page 260" width="207" height="63" style="width:2.412em;height:auto;vertical-align:-0.012em"> and has the value <img class="inline-scan" src="../scans/reflow-inline/p0285/i006-2.png" alt="Original printed text, page 260" width="59" height="63" style="width:0.687em;height:auto;vertical-align:-0.012em">

[![Figure 3.26](../scans/reflow-figures/0285-002-01.png)](../scans/reflow-figures/0285-002-01.png)

**Figure 3.26**

To grasp intuitively the reason for this paradoxical behavior we represent the function graphically <img class="inline-scan" src="../scans/reflow-inline/p0285/i007-1.png" alt="Original inline notation, page 260" width="108" height="85" style="width:1.258em;height:auto;vertical-align:-0.268em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0285/i007-3.png" alt="Original inline notation, page 260" width="189" height="85" style="width:2.202em;height:auto;vertical-align:-0.268em"> It oscillates between the curves <img class="inline-scan" src="../scans/reflow-inline/p0285/i008-1.png" alt="Original inline notation, page 260" width="234" height="77" style="width:2.726em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0285/i008-3.png" alt="Original inline notation, page 260" width="337" height="77" style="width:3.926em;height:auto;vertical-align:-0.198em"> which it touches alternately. Thus the ratio of the heights of the <img class="inline-scan" src="../scans/p0285/i009.png" alt="Original inline notation, page 260" width="367" height="54" style="width:4.276em;height:auto;vertical-align:-0.035em"> of our curve and their distances from the origin steadily becomes smaller. Yet these waves do not become flatter, for their slope, given by the derivative

[![Original typesetting on page 260, passage 3](../../scans/p0285/b003.png)](../../scans/p0285/b003.png)

<a id="page-286"></a>

## Page 261

[Original page](../../scans/p0286.png)

is equal to <img class="inline-scan" src="../scans/reflow-bands/p0286/b001-0.png" alt="Printed notation, page 261" width="106" height="62" style="width:1.235em;height:auto;vertical-align:-0.028em"> at the points <img class="inline-scan" src="../scans/reflow-bands/p0286/b001-1.png" alt="Printed notation, page 261" width="368" height="83" style="width:4.287em;height:auto;vertical-align:-0.214em"> where <img class="inline-scan" src="../scans/reflow-bands/p0286/b001-2.png" alt="Printed notation, page 261" width="430" height="84" style="width:5.010em;height:auto;vertical-align:-0.214em"> and to <img class="inline-scan" src="../scans/reflow-bands/p0286/b001-3.png" alt="Printed notation, page 261" width="105" height="72" style="width:1.223em;height:auto;vertical-align:-0.098em"> at the points <img class="inline-scan" src="../scans/reflow-bands/p0286/b001-4.png" alt="Printed notation, page 261" width="588" height="85" style="width:6.850em;height:auto;vertical-align:-0.214em"> where <img class="inline-scan" src="../scans/reflow-bands/p0286/b001-5.png" alt="Printed notation, page 261" width="510" height="84" style="width:5.942em;height:auto;vertical-align:-0.191em">

In contrast to the possibility illustrated here (that a derivative exist everywhere and yet not be continuous) we state the following simple theorem, which throws light on a whole series of earlier examples and discussions.

<img class="inline-scan" src="../scans/reflow-bands/p0286/b002-0.png" alt="Printed notation, page 261" width="558" height="85" style="width:7.440em;height:auto;vertical-align:-0.365em"> <em>know that</em> <img class="inline-scan" src="../scans/reflow-bands/p0286/b002-1.png" alt="Printed notation, page 261" width="118" height="55" style="width:1.573em;height:auto;vertical-align:-0.045em"> <em>neighborhood</em> <img class="inline-scan" src="../scans/reflow-bands/p0286/b002-2.png" alt="Printed notation, page 261" width="123" height="81" style="width:1.640em;height:auto;vertical-align:-0.325em"> <em>point</em> <img class="inline-scan" src="../scans/reflow-bands/p0286/b002-3.png" alt="Printed notation, page 261" width="619" height="81" style="width:8.253em;height:auto;vertical-align:-0.312em"> <img class="inline-scan" src="../scans/p0286/i001.png" alt="Original inline notation, page 261" width="141" height="80" style="width:1.880em;height:auto;vertical-align:-0.347em"> *is continuous, and that* <img class="inline-scan" src="../scans/p0286/i002.png" alt="Original inline notation, page 261" width="326" height="79" style="width:4.347em;height:auto;vertical-align:-0.307em"> *it also has* <i>a</i> <i>derivative</i> <img class="inline-scan" src="../scans/reflow-inline/p0286/i003-3.png" alt="Original inline notation, page 261" width="155" height="83" style="width:2.067em;height:auto;vertical-align:-0.307em"> <i>and if in</i>

[![Original typesetting on page 261, passage 3](../../scans/p0286/b003.png)](../../scans/p0286/b003.png)

<img class="inline-scan" src="../scans/p0286/i004.png" alt="Original inline notation, page 261" width="220" height="44" style="width:2.809em;height:auto;vertical-align:-0.064em"> The proof follows immediately from the mean value theorem. For we have <img class="inline-scan" src="../scans/reflow-bands/p0286/b004-0.png" alt="Printed notation, page 261" width="908" height="85" style="width:11.592em;height:auto;vertical-align:-0.324em"> where <img class="inline-scan" src="../scans/reflow-bands/p0286/b004-1.png" alt="Printed notation, page 261" width="34" height="62" style="width:0.434em;height:auto;vertical-align:-0.107em"> is a value intermediate between <img class="inline-scan" src="../scans/reflow-bands/p0286/b004-2.png" alt="Printed notation, page 261" width="591" height="64" style="width:7.545em;height:auto;vertical-align:-0.107em"> now tends to zero by hypothesis <img class="inline-scan" src="../scans/reflow-bands/p0286/b004-3.png" alt="Printed notation, page 261" width="158" height="84" style="width:2.017em;height:auto;vertical-align:-0.324em"> tends to <img class="inline-scan" src="../scans/reflow-bands/p0286/b004-4.png" alt="Printed notation, page 261" width="59" height="70" style="width:0.753em;height:auto;vertical-align:-0.184em"> and our statement follows at once.

A companion theorem may be proved in a similar way: If the function <img class="inline-scan" src="../../scans/p0286/i005.png" alt="Original inline notation, page 261" width="142" height="80" style="width:1.813em;height:auto;vertical-align:-0.294em"> is continuous in <img class="inline-scan" src="../../scans/p0286/i006.png" alt="Original inline notation, page 261" width="345" height="65" style="width:4.404em;height:auto;vertical-align:-0.140em"> and for <img class="inline-scan" src="../../scans/p0286/i007.png" alt="Original inline notation, page 261" width="346" height="60" style="width:4.417em;height:auto;vertical-align:-0.051em"> possesses a derivative which increases beyond all bounds as <img class="inline-scan" src="../../scans/p0286/i008.png" alt="Original inline notation, page 261" width="39" height="35" style="width:0.498em;height:auto;vertical-align:0.013em"> tends to <img class="inline-scan" src="../../scans/p0286/i009.png" alt="Original inline notation, page 261" width="56" height="49" style="width:0.715em;height:auto;vertical-align:-0.140em"> the right-hand difference quotient <img class="inline-scan" src="../scans/reflow-inline/p0286/i010-1.png" alt="Original printed text, page 261" width="638" height="82" style="width:8.145em;height:auto;vertical-align:-0.319em"> also increases beyond all bounds as <i>h</i> tends to zero, so that no finite right-hand derivative exists at <img class="inline-scan" src="../../scans/p0286/i014.png" alt="Original inline notation, page 261" width="211" height="38" style="width:2.694em;height:auto;vertical-align:0.000em"> The geometrical meaning of this statement is that at the point with the (finite) coordinates <img class="inline-scan" src="../scans/reflow-inline/p0286/i015-1.png" alt="Original inline notation, page 261" width="244" height="79" style="width:3.115em;height:auto;vertical-align:-0.306em"> the curve has. a vertical tangent.

### Part B Techniques of Integration {#chapter-03-s12}

*Explicit Functions*

A wide class of functions can be constructed from the elementary <img class="inline-scan" src="../scans/reflow-inline/p0286/i016-1.png" alt="Original printed text, page 261" width="352" height="85" style="width:4.101em;height:auto;vertical-align:-0.256em"> by repeated rational operations, that is, addition, multi- plication, division, and furthermore by the operations of forming inverse functions and of compounding functions. The functions thus described form the class of <em>"explicit" functions</em> or "closed <img class="inline-scan" src="../scans/reflow-bands/p0286/b006-0.png" alt="Printed notation, page 261" width="494" height="89" style="width:5.755em;height:auto;vertical-align:-0.296em"> As a result of Part A of this chapter we state the rather general fact: *Every explicit function can be differentiated and its derivative is again an* *explicit function.*

Thus we have attained a fairly complete mastery of the operation or the "algorithm" of differentiation. Yet, the inverse process, that of

[![Original typesetting on page 261, passage 7](../../scans/p0286/b007.png)](../../scans/p0286/b007.png)

<img class="inline-scan" src="../../scans/p0286/i020.png" alt="Original inline notation, page 261" width="20" height="30" style="width:0.276em;height:auto;vertical-align:0.290em"> It should be emphasized that the distinction between "elementary" and "explicit" functions and others is in itself somewhat arbitrary. For us the term "elementary" function includes just the rational functions, the trigonometric and exponential functions, and their inverses.

<img class="inline-scan" src="../../scans/p0286/i021.png" alt="Original inline notation, page 261" width="21" height="31" style="width:0.290em;height:auto;vertical-align:0.290em"> This name indicates that we shall encounter many other functions which cannot be represented in this fashion but which can be constructed by means of limiting processes such as infinite series.

<a id="page-287"></a>

## Page 262

[Original page](../../scans/p0287.png)

integration, is generally speaking more important and presents the

[![Original typesetting on page 262, passage 1](../scans/p0287/b001.png)](../scans/p0287/b001.png)

fundamental theorem of calculus: To every formula of differentiation <img class="inline-scan" src="../../scans/p0287/i001.png" alt="Original inline notation, page 262" width="439" height="84" style="width:5.216em;height:auto;vertical-align:-0.226em"> there corresponds an equivalent formula for the primitive functions <img class="inline-scan" src="../scans/reflow-inline/p0287/i002-2.png" alt="Original inline notation, page 262" width="403" height="82" style="width:4.788em;height:auto;vertical-align:-0.238em"> or the integral:

[![Original typesetting on page 262, passage 2](../../scans/p0287/b002.png)](../../scans/p0287/b002.png)

more explicit formulas of differentiation are derived, additional explicit functions can be integrated in terms of explicit functions. A first table of integrals is listed on <img class="inline-scan" src="../scans/p0287/i003.png" alt="Original inline notation, page 262" width="246" height="84" style="width:2.923em;height:auto;vertical-align:-0.273em"> in principle, it would not be difficult, although impractical and confusing, to extend such a table very much.

In the early phases of the development of calculus many mathematicians tried to find, in explicit or closed form, the integral or primitive function for every explicitly given function.

It took some time before it was realized that in principle this problem cannot be solved; on the contrary, for some quite elementary integrands the integral just cannot be expressed in terms of elementary functions (see <img class="inline-scan" src="../scans/p0287/i004.png" alt="Original inline notation, page 262" width="254" height="85" style="width:3.018em;height:auto;vertical-align:-0.297em"> Thus the need for studying new types <img class="inline-scan" src="../scans/p0287/i005.png" alt="Original inline notation, page 262" width="413" height="64" style="width:4.907em;height:auto;vertical-align:0.000em"> generated by integration processes from elementary functions <img class="inline-scan" src="../scans/p0287/i006.png" alt="Original inline notation, page 262" width="262" height="63" style="width:3.113em;height:auto;vertical-align:0.012em"> an important stimulus for the development of analysis. Nevertheless the desire to integrate-when feasible-given <img class="inline-scan" src="../scans/reflow-inline/p0287/i009-1.png" alt="Original printed text, page 262" width="275" height="86" style="width:3.267em;height:auto;vertical-align:-0.261em"> functions explicitly without getting hopelessly entangled in tedious consultation of tables or numerical computations has led to some simple devices which provide a certain flexibility for transforming given integrals; in fact, these devices permit us to carry out the integration by reduction to one of the elementary integrals in the Table of Integrals.

Section <img class="inline-scan" src="../scans/reflow-inline/p0287/i010-2.png" alt="Original inline notation, page 262" width="98" height="64" style="width:1.164em;height:auto;vertical-align:-0.071em"> will be devoted to the development of such useful devices. In this connection the beginner should be cautioned against merely memorizing the many formulas obtained by using these technical devices. The student should instead direct his efforts toward gaining. a clear understanding of the <i>methods</i> of integration and learning how to apply them. Moreover, he should remember <img class="inline-scan" src="../scans/reflow-inline/p0287/i023-1.png" alt="Original printed text, page 262" width="170" height="64" style="width:2.020em;height:auto;vertical-align:0.012em"> even when inte- gration by these devices is impossible, the *integral does exist* (at least for all continuous functions), and can actually be calculated to as high a degree of accuracy as is desired by means of numerical methods <img class="inline-scan" src="../scans/reflow-inline/p0287/i027-2.png" alt="Original printed text, page 262" width="207" height="64" style="width:2.459em;height:auto;vertical-align:0.012em">

[![Original typesetting on page 262, passage 3](../scans/p0287/b003.png)](../scans/p0287/b003.png)

In Part <img class="inline-scan" src="../../scans/p0287/i028.png" alt="Original inline notation, page 262" width="57" height="61" style="width:0.677em;height:auto;vertical-align:-0.059em"> of this chapter we shall endeavor to extend our conceptions of integration and integral, quite apart from the problem of the tech- nique of integration.

<a id="page-288"></a>

## Page 263

[Original page](../../scans/p0288.png)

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

<a id="page-289"></a>

## Page 264

[Original page](../../scans/p0289.png)

[![Original typesetting on page 264, passage 1](../scans/p0289/b001.png)](../scans/p0289/b001.png)

To each of the differentiation formulas proved earlier there corresponds an equivalent integration formula. Since these elementary integrals are used time and again as materials for the art of integration, we collect them in a Table. The right-hand column con- tains a number of elementary functions and the left-hand column the corresponding derivatives. If we read the table from left to right, we obtain in the right-hand column an indefinite integral of the function in the left-hand column.

We also remind the reader of the fundamental theorems of the differential and integral calculus, proved in Section <img class="inline-scan" src="../../scans/p0289/i005.png" alt="Original inline notation, page 264" width="125" height="72" style="width:1.485em;height:auto;vertical-align:-0.154em"> in particular, of the fact that any definite integral is obtained from the indefinite integral <img class="inline-scan" src="../scans/reflow-bands/p0289/b002-0.png" alt="Printed notation, page 264" width="146" height="80" style="width:1.735em;height:auto;vertical-align:-0.230em"> by the <img class="inline-scan" src="../scans/reflow-bands/p0289/b002-1.png" alt="Printed notation, page 264" width="306" height="67" style="width:3.636em;height:auto;vertical-align:-0.039em">

[![Original typesetting, page 264](../scans/reflow-bands/p0289/b002-2.png)](../scans/reflow-bands/p0289/b002-2.png)

In the following sections we shall attempt to reduce the calculation of integrals of given functions in some way or other to the elementary integrals collected in our Table. Apart from special artifices which are learned only from experience, this reduction is based essentially on two useful methods: "substitution" and "integration by parts." Each of these methods enables us to transform a given integral <img class="inline-scan" src="../../scans/p0289/i006.png" alt="Original inline notation, page 264" width="65" height="74" style="width:0.772em;height:auto;vertical-align:-0.154em"> many ways; the object of such transformations mostly is to reduce the given integral, in one step or in a sequence of steps, to one or more of the <img class="inline-scan" src="../scans/reflow-inline/p0289/i007-1.png" alt="Original printed text, page 264" width="383" height="97" style="width:4.551em;height:auto;vertical-align:-0.309em"> integration formulas given above.

### 3.9 The Method of Substitution {#chapter-03-s14}

*Integrating Compound Functions*

The first of these methods is the *introduction of* <img class="inline-scan" src="../../scans/p0289/i009.png" alt="Original inline notation, page 264" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.036em"> *new variable* (that is, the method of *substitution* or *transformation).* It aims at reducing the integration of composite functions-such as functions of

[![Original typesetting on page 264, passage 3](../../scans/p0289/b003.png)](../../scans/p0289/b003.png)

<img class="inline-scan" src="../../scans/p0289/i010.png" alt="Original inline notation, page 264" width="63" height="41" style="width:0.764em;height:auto;vertical-align:0.000em"> *The Substitution Formula. Integral of* <img class="inline-scan" src="../../scans/p0289/i011.png" alt="Original inline notation, page 264" width="41" height="41" style="width:0.497em;height:auto;vertical-align:0.000em"> *Composite Function*

The rule for integrating composite functions follows from the corresponding chain rule for differentiation. For a composite function

[![Original typesetting on page 264, passage 4](../../scans/p0289/b004.png)](../../scans/p0289/b004.png)

<img class="inline-scan" src="../../scans/p0289/i012.png" alt="Original inline notation, page 264" width="26" height="39" style="width:0.363em;height:auto;vertical-align:0.307em"> We shall not discuss in this chapter the somewhat different problem of calculating special definite integrals without first finding a general primitive function.

<a id="page-290"></a>

## Page 265

[Original page](../../scans/p0290.png)

<img class="inline-scan" src="../scans/reflow-inline/p0290/i001-1.png" alt="Original printed text, page 265" width="528" height="83" style="width:6.152em;height:auto;vertical-align:-0.233em"> we have (see <img class="inline-scan" src="../scans/reflow-inline/p0290/i002-2.png" alt="Original printed text, page 265" width="242" height="85" style="width:2.819em;height:auto;vertical-align:-0.291em">

[![Original typesetting on page 265, passage 1](../../scans/p0290/b001.png)](../../scans/p0290/b001.png)

It is sufficient for the validity of this formula that the functions <img class="inline-scan" src="../scans/reflow-inline/p0290/i006-2.png" alt="Original printed text, page 265" width="314" height="84" style="width:3.658em;height:auto;vertical-align:-0.256em"> and <i>F</i>(<i>x</i>) are continuously differentiable in their arguments <img class="inline-scan" src="../../scans/p0290/i008.png" alt="Original inline notation, page 265" width="160" height="54" style="width:1.864em;height:auto;vertical-align:-0.186em"> respectively, and that <img class="inline-scan" src="../../scans/p0290/i009.png" alt="Original inline notation, page 265" width="145" height="78" style="width:1.689em;height:auto;vertical-align:-0.198em"> is defined for the values <img class="inline-scan" src="../../scans/p0290/i010.png" alt="Original inline notation, page 265" width="41" height="38" style="width:0.478em;height:auto;vertical-align:0.023em"> assumed by the function <img class="inline-scan" src="../scans/reflow-inline/p0290/i011-2.png" alt="Original inline notation, page 265" width="312" height="84" style="width:3.635em;height:auto;vertical-align:-0.210em"> (that is, the range of the function <img class="inline-scan" src="../../scans/p0290/i012.png" alt="Original inline notation, page 265" width="47" height="84" style="width:0.548em;height:auto;vertical-align:-0.221em"> must belong to the domain of <img class="inline-scan" src="../scans/reflow-bands/p0290/b002-0.png" alt="Printed notation, page 265" width="103" height="80" style="width:1.200em;height:auto;vertical-align:-0.214em"> Integrating the formula between the limits <img class="inline-scan" src="../scans/reflow-bands/p0290/b002-1.png" alt="Printed notation, page 265" width="212" height="43" style="width:2.470em;height:auto;vertical-align:-0.040em"> and

[![Original typesetting, page 265](../scans/reflow-bands/p0290/b002-2.png)](../scans/reflow-bands/p0290/b002-2.png)

If here

[![Original typesetting on page 265, passage 3](../../scans/p0290/b003.png)](../../scans/p0290/b003.png)

we have

[![Original typesetting on page 265, passage 4](../../scans/p0290/b004.png)](../../scans/p0290/b004.png)

Setting <img class="inline-scan" src="../scans/reflow-inline/p0290/i013-2.png" alt="Original inline notation, page 265" width="430" height="88" style="width:5.160em;height:auto;vertical-align:-0.300em"> we obtain the *basic substitution formula*

[![Original typesetting on page 265, passage 5](../../scans/p0290/b005.png)](../../scans/p0290/b005.png)

or, written suggestively in Leibnitz's notation with the differential

[![Original typesetting on page 265, passage 6](../../scans/p0290/b006.png)](../../scans/p0290/b006.png)

Here <img class="inline-scan" src="../scans/reflow-inline/p0290/i014-2.png" alt="Original printed text, page 265" width="312" height="87" style="width:3.635em;height:auto;vertical-align:-0.256em"> may be any function which is defined and has a con- tinuous derivative in the interval <img class="inline-scan" src="../../scans/p0290/i018.png" alt="Original inline notation, page 265" width="48" height="61" style="width:0.559em;height:auto;vertical-align:-0.047em"> with end points <img class="inline-scan" src="../scans/reflow-inline/p0290/i019-1.png" alt="Original inline notation, page 265" width="42" height="82" style="width:0.489em;height:auto;vertical-align:-0.233em"> and <img class="inline-scan" src="../scans/reflow-inline/p0290/i019-3.png" alt="Original inline notation, page 265" width="73" height="82" style="width:0.850em;height:auto;vertical-align:-0.233em"> it maps those end points into <img class="inline-scan" src="../scans/reflow-inline/p0290/i021-2.png" alt="Original printed text, page 265" width="206" height="85" style="width:2.400em;height:auto;vertical-align:-0.280em"> and <img class="inline-scan" src="../scans/reflow-inline/p0290/i021-4.png" alt="Original printed text, page 265" width="206" height="85" style="width:2.400em;height:auto;vertical-align:-0.280em"> respectively; the function <i>f</i>(<i>x</i>) is assumed to be continuous in an interval <i>I</i> containing the images of all points of <img class="inline-scan" src="../../scans/p0290/i027.png" alt="Original inline notation, page 265" width="45" height="60" style="width:0.524em;height:auto;vertical-align:-0.012em"> under the mapping <img class="inline-scan" src="../scans/reflow-inline/p0290/i028-1.png" alt="Original inline notation, page 265" width="66" height="91" style="width:0.769em;height:auto;vertical-align:-0.315em"> For <i>F</i>(<i>x</i>) we can take any primitive

[![Original typesetting on page 265, passage 7](../../scans/p0290/b007.png)](../../scans/p0290/b007.png)

As should be noticed the substitution rule <img class="inline-scan" src="../../scans/p0290/i029.png" alt="Original inline notation, page 265" width="133" height="81" style="width:1.550em;height:auto;vertical-align:-0.198em"> does not require that the mapping <img class="inline-scan" src="../../scans/p0290/i030.png" alt="Original inline notation, page 265" width="310" height="84" style="width:3.612em;height:auto;vertical-align:-0.198em"> map points between <img class="inline-scan" src="../scans/reflow-inline/p0290/i031-1.png" alt="Original inline notation, page 265" width="42" height="81" style="width:0.489em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0290/i031-3.png" alt="Original inline notation, page 265" width="43" height="81" style="width:0.501em;height:auto;vertical-align:-0.198em"> only on points between <img class="inline-scan" src="../scans/reflow-inline/p0290/i032-2.png" alt="Original inline notation, page 265" width="263" height="83" style="width:3.064em;height:auto;vertical-align:-0.245em"> or that different values <img class="inline-scan" src="../../scans/p0290/i033.png" alt="Original inline notation, page 265" width="39" height="49" style="width:0.454em;height:auto;vertical-align:-0.082em"> are mapped into different <img class="inline-scan" src="../../scans/p0290/i034.png" alt="Original inline notation, page 265" width="71" height="56" style="width:0.827em;height:auto;vertical-align:-0.140em"> all that matters is that <img class="inline-scan" src="../scans/reflow-inline/p0290/i035-1.png" alt="Original inline notation, page 265" width="42" height="81" style="width:0.489em;height:auto;vertical-align:-0.186em"> and <img class="inline-scan" src="../scans/reflow-inline/p0290/i035-3.png" alt="Original inline notation, page 265" width="44" height="81" style="width:0.513em;height:auto;vertical-align:-0.186em"> are mapped into <img class="inline-scan" src="../../scans/p0290/i036.png" alt="Original inline notation, page 265" width="40" height="42" style="width:0.466em;height:auto;vertical-align:0.012em"> and band <img class="inline-scan" src="../../scans/p0290/i037.png" alt="Original inline notation, page 265" width="304" height="79" style="width:3.542em;height:auto;vertical-align:-0.186em"> is defined for the values <i>x</i> taken by <img class="inline-scan" src="../scans/reflow-inline/p0290/i040-2.png" alt="Original printed text, page 265" width="143" height="87" style="width:1.666em;height:auto;vertical-align:-0.280em"> for <i>u</i> between <img class="inline-scan" src="../scans/reflow-inline/p0290/i040-6.png" alt="Original printed text, page 265" width="40" height="87" style="width:0.466em;height:auto;vertical-align:-0.280em"> and <img class="inline-scan" src="../scans/reflow-inline/p0290/i040-8.png" alt="Original printed text, page 265" width="62" height="87" style="width:0.722em;height:auto;vertical-align:-0.280em">

In terms of indefinite integrals the substitution rule takes the form

[![Original typesetting on page 265, passage 8](../../scans/p0290/b008.png)](../../scans/p0290/b008.png)

<a id="page-291"></a>

## Page 266

[Original page](../../scans/p0291.png)

The differential symbols

[![Original typesetting on page 266, passage 1](../../scans/p0291/b001.png)](../../scans/p0291/b001.png)

become identical if we formally cancel the symbols <img class="inline-scan" src="../../scans/p0291/i001.png" alt="Original inline notation, page 266" width="83" height="63" style="width:1.016em;height:auto;vertical-align:-0.012em"> in the numerator

[![Original typesetting, page 266](../scans/reflow-bands/p0291/b002-0.png)](../scans/reflow-bands/p0291/b002-0.png)

make the substitution <img class="inline-scan" src="../scans/reflow-bands/p0291/b002-1.png" alt="Printed notation, page 266" width="336" height="86" style="width:4.114em;height:auto;vertical-align:-0.261em"> assuming <img class="inline-scan" src="../scans/reflow-bands/p0291/b002-2.png" alt="Printed notation, page 266" width="313" height="86" style="width:3.833em;height:auto;vertical-align:-0.261em"> in the interval considered; then

[![Original typesetting on page 266, passage 3](../../scans/p0291/b003.png)](../../scans/p0291/b003.png)

or changing the name of the variable <img class="inline-scan" src="../../scans/p0291/i002.png" alt="Original inline notation, page 266" width="40" height="42" style="width:0.490em;height:auto;vertical-align:-0.024em"> again into <img class="inline-scan" src="../../scans/p0291/i003.png" alt="Original inline notation, page 266" width="61" height="55" style="width:0.747em;height:auto;vertical-align:-0.159em">

[![Original typesetting on page 266, passage 4](../../scans/p0291/b004.png)](../../scans/p0291/b004.png)

If in this important formula we substitute particular functions, such

[![Original typesetting on page 266, passage 5](../../scans/p0291/b005.png)](../../scans/p0291/b005.png)

*Further Examples.*

[![Original typesetting on page 266, passage 6](../../scans/p0291/b006.png)](../../scans/p0291/b006.png)

We finally consider

[![Original typesetting, page 266](../scans/reflow-bands/p0291/b007-0.png)](../scans/reflow-bands/p0291/b007-0.png)

Here <img class="inline-scan" src="../scans/reflow-bands/p0291/b007-1.png" alt="Printed notation, page 266" width="569" height="73" style="width:7.672em;height:auto;vertical-align:-0.194em"> and hence

[![Original typesetting, page 266](../scans/reflow-bands/p0291/b007-2.png)](../scans/reflow-bands/p0291/b007-2.png)

<img class="inline-scan" src="../../scans/p0291/i004.png" alt="Original inline notation, page 266" width="21" height="29" style="width:0.286em;height:auto;vertical-align:0.232em"> These and the following formulas are easily verified by showing that differentiation of the result gives us back the integrand.

<a id="page-292"></a>

## Page 267

[Original page](../../scans/p0292.png)

The same substitution <img class="inline-scan" src="../../scans/p0292/i001.png" alt="Original inline notation, page 267" width="306" height="57" style="width:3.747em;height:auto;vertical-align:-0.012em"> gives for any <img class="inline-scan" src="../../scans/p0292/i002.png" alt="Original inline notation, page 267" width="425" height="80" style="width:5.204em;height:auto;vertical-align:-0.294em"> continuous in

[![Original typesetting, page 267](../scans/reflow-bands/p0292/b001-0.png)](../scans/reflow-bands/p0292/b001-0.png)

tion formula to a case where the mapping function <img class="inline-scan" src="../scans/reflow-bands/p0292/b001-1.png" alt="Printed notation, page 267" width="713" height="72" style="width:8.731em;height:auto;vertical-align:-0.213em"> is not monotonic throughout the interval <img class="inline-scan" src="../scans/reflow-bands/p0292/b001-2.png" alt="Printed notation, page 267" width="368" height="70" style="width:4.506em;height:auto;vertical-align:-0.201em"> We find

[![Original typesetting, page 267](../scans/reflow-bands/p0292/b001-3.png)](../scans/reflow-bands/p0292/b001-3.png)

*Other Forms of the Rule*

In many applications the integral to be evaluated is given in the form

[![Original typesetting on page 267, passage 2](../../scans/p0292/b002.png)](../../scans/p0292/b002.png)

in which the integrand appears as the composite function <img class="inline-scan" src="../../scans/p0292/i004.png" alt="Original inline notation, page 267" width="233" height="83" style="width:2.853em;height:auto;vertical-align:-0.269em"> without the additional factor <img class="inline-scan" src="../../scans/p0292/i005.png" alt="Original inline notation, page 267" width="183" height="83" style="width:2.241em;height:auto;vertical-align:-0.245em"> We can apply the substitution rule <img class="inline-scan" src="../../scans/p0292/i006.png" alt="Original inline notation, page 267" width="133" height="79" style="width:1.629em;height:auto;vertical-align:-0.220em"> if we succeed in writing the integrand <img class="inline-scan" src="../../scans/p0292/i007.png" alt="Original inline notation, page 267" width="233" height="82" style="width:2.853em;height:auto;vertical-align:-0.257em"> in the <img class="inline-scan" src="../../scans/p0292/i008.png" alt="Original inline notation, page 267" width="615" height="87" style="width:7.531em;height:auto;vertical-align:-0.318em"> This can always be achieved under the assumption that the function <img class="inline-scan" src="../scans/reflow-inline/p0292/i009-1.png" alt="Original printed text, page 267" width="311" height="84" style="width:3.732em;height:auto;vertical-align:-0.240em"> has a continuous derivative <img class="inline-scan" src="../scans/reflow-inline/p0292/i010-2.png" alt="Original printed text, page 267" width="174" height="86" style="width:2.088em;height:auto;vertical-align:-0.252em"> <i>which</i> <i>does not vanish.</i> For then there exists an inverse function <img class="inline-scan" src="../../scans/p0292/i012.png" alt="Original inline notation, page 267" width="310" height="82" style="width:3.796em;height:auto;vertical-align:-0.245em"> with a continue-us

[![Original typesetting, page 267](../scans/reflow-bands/p0292/b003-0.png)](../scans/reflow-bands/p0292/b003-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0292/b003-1.png" alt="Printed notation, page 267" width="305" height="85" style="width:3.735em;height:auto;vertical-align:-0.262em"> we have indeed <img class="inline-scan" src="../scans/reflow-bands/p0292/b003-2.png" alt="Printed notation, page 267" width="1319" height="90" style="width:16.151em;height:auto;vertical-align:-0.323em"> and we obtain from the substitution rule

[![Original typesetting on page 267, passage 4](../../scans/p0292/b004.png)](../../scans/p0292/b004.png)

The assumption <img class="inline-scan" src="../../scans/p0292/i013.png" alt="Original inline notation, page 267" width="332" height="84" style="width:4.065em;height:auto;vertical-align:-0.245em"> has been introduced in order to prevent the expression <img class="inline-scan" src="../scans/reflow-inline/p0292/i014-2.png" alt="Original inline notation, page 267" width="190" height="86" style="width:2.327em;height:auto;vertical-align:-0.282em"> in formula <img class="inline-scan" src="../../scans/p0292/i015.png" alt="Original inline notation, page 267" width="133" height="78" style="width:1.629em;height:auto;vertical-align:-0.196em"> from becoming infinite.

The beginner must never forget that in substituting <i>u</i> for <img class="inline-scan" src="../scans/reflow-inline/p0292/i016-3.png" alt="Original inline notation, page 267" width="142" height="81" style="width:1.739em;height:auto;vertical-align:-0.245em"> in an integral one must not merely express the old variable <img class="inline-scan" src="../../scans/p0292/i017.png" alt="Original inline notation, page 267" width="42" height="38" style="width:0.514em;height:auto;vertical-align:0.024em"> in terms of the new one, <img class="inline-scan" src="../../scans/p0292/i018.png" alt="Original inline notation, page 267" width="59" height="53" style="width:0.722em;height:auto;vertical-align:-0.184em"> and then integrate with respect to this new variable; instead, before integrating one must multiply by the derivative of the original variable <img class="inline-scan" src="../../scans/p0292/i019.png" alt="Original inline notation, page 267" width="41" height="39" style="width:0.502em;height:auto;vertical-align:0.012em"> with respect to the new variable <img class="inline-scan" src="../../scans/p0292/i020.png" alt="Original inline notation, page 267" width="59" height="41" style="width:0.722em;height:auto;vertical-align:-0.012em"> This, of course, is

[![Original typesetting, page 267](../scans/reflow-bands/p0292/b005-0.png)](../scans/reflow-bands/p0292/b005-0.png)

we must not forget to change the limits <img class="inline-scan" src="../scans/reflow-bands/p0292/b005-1.png" alt="Printed notation, page 267" width="311" height="76" style="width:3.808em;height:auto;vertical-align:-0.188em"> into the corresponding limits <img class="inline-scan" src="../scans/reflow-inline/p0292/i021-2.png" alt="Original printed text, page 267" width="313" height="81" style="width:3.833em;height:auto;vertical-align:-0.233em"> and <img class="inline-scan" src="../scans/reflow-inline/p0292/i021-4.png" alt="Original printed text, page 267" width="312" height="81" style="width:3.820em;height:auto;vertical-align:-0.233em"> for the variable <i>u</i>.

<a id="page-293"></a>

## Page 268

[Original page](../../scans/p0293.png)

*Examples.* In order to calculate <img class="inline-scan" src="../../scans/p0293/i001.png" alt="Original inline notation, page 268" width="347" height="91" style="width:4.206em;height:auto;vertical-align:-0.291em"> we take <img class="inline-scan" src="../scans/reflow-inline/p0293/i002-1.png" alt="Original inline notation, page 268" width="479" height="70" style="width:5.806em;height:auto;vertical-align:-0.170em"> and

[![Original typesetting, page 268](../scans/reflow-bands/p0293/b001-0.png)](../scans/reflow-bands/p0293/b001-0.png)

If we now introduce <img class="inline-scan" src="../scans/reflow-bands/p0293/b001-1.png" alt="Printed notation, page 268" width="230" height="58" style="width:2.788em;height:auto;vertical-align:-0.041em"> into the integral as the new variable, then it is transformed, <img class="inline-scan" src="../scans/reflow-bands/p0293/b001-2.png" alt="Printed notation, page 268" width="105" height="48" style="width:1.273em;height:auto;vertical-align:-0.052em"> into <img class="inline-scan" src="../scans/reflow-bands/p0293/b001-3.png" alt="Printed notation, page 268" width="300" height="76" style="width:3.636em;height:auto;vertical-align:-0.210em"> but into

[![Original typesetting, page 268](../scans/reflow-bands/p0293/b001-4.png)](../scans/reflow-bands/p0293/b001-4.png)

this may, of course, be verified at once by differentiating the right-hand side.

If we integrate with respect to <img class="inline-scan" src="../scans/reflow-bands/p0293/b002-0.png" alt="Printed notation, page 268" width="41" height="37" style="width:0.497em;height:auto;vertical-align:0.032em"> between the limits zero and <img class="inline-scan" src="../scans/reflow-bands/p0293/b002-1.png" alt="Printed notation, page 268" width="122" height="76" style="width:1.479em;height:auto;vertical-align:-0.210em"> the corresponding limits for <img class="inline-scan" src="../scans/reflow-bands/p0293/b002-2.png" alt="Printed notation, page 268" width="235" height="59" style="width:2.848em;height:auto;vertical-align:-0.029em"> are zero and <img class="inline-scan" src="../scans/reflow-bands/p0293/b002-3.png" alt="Printed notation, page 268" width="104" height="75" style="width:1.261em;height:auto;vertical-align:-0.199em"> and we obtain

[![Original typesetting, page 268](../scans/reflow-bands/p0293/b002-4.png)](../scans/reflow-bands/p0293/b002-4.png)

<img class="inline-scan" src="../scans/reflow-bands/p0293/b002-5.png" alt="Printed notation, page 268" width="123" height="86" style="width:1.491em;height:auto;vertical-align:-0.186em"> from which <img class="inline-scan" src="../scans/reflow-bands/p0293/b002-6.png" alt="Printed notation, page 268" width="479" height="77" style="width:5.806em;height:auto;vertical-align:-0.210em"> Since <img class="inline-scan" src="../scans/reflow-bands/p0293/b002-7.png" alt="Printed notation, page 268" width="363" height="74" style="width:4.400em;height:auto;vertical-align:-0.210em"> we have

[![Original typesetting, page 268](../scans/reflow-bands/p0293/b002-8.png)](../scans/reflow-bands/p0293/b002-8.png)

As another example we consider the integral of <img class="inline-scan" src="../scans/p0293/i005.png" alt="Original inline notation, page 268" width="213" height="73" style="width:2.582em;height:auto;vertical-align:-0.182em"> for the interval <img class="inline-scan" src="../scans/reflow-bands/p0293/b003-0.png" alt="Printed notation, page 268" width="368" height="80" style="width:4.461em;height:auto;vertical-align:-0.235em"> We have for <img class="inline-scan" src="../scans/reflow-bands/p0293/b003-1.png" alt="Printed notation, page 268" width="1114" height="78" style="width:13.503em;height:auto;vertical-align:-0.211em"> and hence

[![Original typesetting, page 268](../scans/reflow-bands/p0293/b003-2.png)](../scans/reflow-bands/p0293/b003-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0293/b003-3.png" alt="Printed notation, page 268" width="244" height="62" style="width:2.958em;height:auto;vertical-align:-0.040em"> <em>Alternative Derivation</em> <img class="inline-scan" src="../scans/reflow-bands/p0293/b003-4.png" alt="Printed notation, page 268" width="636" height="79" style="width:7.709em;height:auto;vertical-align:-0.222em"> <em>Formula</em>

Our integration formula <img class="inline-scan" src="../../scans/p0293/i006.png" alt="Original inline notation, page 268" width="134" height="79" style="width:1.624em;height:auto;vertical-align:-0.230em"> with a slight change of notation can also be interpreted in a direct manner, based on the meaning of the definite integral as a limit <img class="inline-scan" src="../../scans/p0293/i007.png" alt="Original inline notation, page 268" width="131" height="62" style="width:1.588em;height:auto;vertical-align:-0.036em"> sum instead of being deduced from the chain rule of <img class="inline-scan" src="../scans/reflow-bands/p0293/b004-0.png" alt="Printed notation, page 268" width="549" height="65" style="width:6.655em;height:auto;vertical-align:-0.053em"> To calculate the integral

[![Original typesetting, page 268](../scans/reflow-bands/p0293/b004-1.png)](../scans/reflow-bands/p0293/b004-1.png)

(for the case <img class="inline-scan" src="../../scans/p0293/i008.png" alt="Original inline notation, page 268" width="254" height="78" style="width:3.079em;height:auto;vertical-align:-0.194em"> we begin with an arbitrary subdivision of the interval <img class="inline-scan" src="../scans/reflow-inline/p0293/i009-2.png" alt="Original inline notation, page 268" width="394" height="76" style="width:4.776em;height:auto;vertical-align:-0.194em"> and then make the subdivision finer and finer. We choose these subdivisions in the following way. If the function <img class="inline-scan" src="../scans/reflow-inline/p0293/i010-1.png" alt="Original printed text, page 268" width="310" height="81" style="width:3.758em;height:auto;vertical-align:-0.255em"> is assumed to be monotonic increasing, there is a one-to-one correspondence between the interval <img class="inline-scan" src="../../scans/p0293/i014.png" alt="Original inline notation, page 268" width="372" height="76" style="width:4.509em;height:auto;vertical-align:-0.170em"> on the <img class="inline-scan" src="../scans/p0293/i015.png" alt="Original inline notation, page 268" width="202" height="64" style="width:2.448em;height:auto;vertical-align:0.012em"> and an

[![Original typesetting on page 268, passage 5](../../scans/p0293/b005.png)](../../scans/p0293/b005.png)

<img class="inline-scan" src="../../scans/p0293/i016.png" alt="Original inline notation, page 268" width="20" height="31" style="width:0.279em;height:auto;vertical-align:0.251em"> The result obtained in this way is again restricted to monotonic substitutions and thus is less general than formula <img class="inline-scan" src="../../scans/p0293/i017.png" alt="Original inline notation, page 268" width="112" height="62" style="width:1.563em;height:auto;vertical-align:-0.167em"> furnished by the chain rule (on <img class="inline-scan" src="../scans/p0293/i018.png" alt="Original inline notation, page 268" width="224" height="72" style="width:3.126em;height:auto;vertical-align:-0.265em">

<a id="page-294"></a>

## Page 269

[Original page](../../scans/p0294.png)

interval <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-0.png" alt="Printed notation, page 269" width="384" height="84" style="width:4.474em;height:auto;vertical-align:-0.226em"> of the values of <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-1.png" alt="Printed notation, page 269" width="334" height="83" style="width:3.891em;height:auto;vertical-align:-0.238em"> where <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-2.png" alt="Printed notation, page 269" width="315" height="85" style="width:3.670em;height:auto;vertical-align:-0.249em"> and <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-3.png" alt="Printed notation, page 269" width="336" height="83" style="width:3.915em;height:auto;vertical-align:-0.226em"> We divide this <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-4.png" alt="Printed notation, page 269" width="339" height="65" style="width:3.950em;height:auto;vertical-align:-0.028em"> into <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-5.png" alt="Printed notation, page 269" width="41" height="43" style="width:0.478em;height:auto;vertical-align:-0.016em"> parts <img class="inline-scan" src="../scans/reflow-bands/p0294/b001-6.png" alt="Printed notation, page 269" width="500" height="91" style="width:5.825em;height:auto;vertical-align:-0.284em"> there is <img class="inline-scan" src="../scans/p0294/i001.png" alt="Original inline notation, page 269" width="40" height="42" style="width:0.466em;height:auto;vertical-align:-0.012em"> *corresponding* subdivision of the <img class="inline-scan" src="../scans/p0294/i002.png" alt="Original inline notation, page 269" width="334" height="63" style="width:3.891em;height:auto;vertical-align:-0.012em"> into subintervals which, in general, are not all of the same length. We denote the points of division of the <img class="inline-scan" src="../scans/reflow-inline/p0294/i003-2.png" alt="Original printed text, page 269" width="337" height="85" style="width:3.926em;height:auto;vertical-align:-0.280em"> by

[![Original typesetting on page 269, passage 2](../../scans/p0294/b002.png)](../../scans/p0294/b002.png)

and the lengths of the corresponding <img class="inline-scan" src="../scans/reflow-inline/p0294/i004-1.png" alt="Original inline notation, page 269" width="216" height="84" style="width:2.516em;height:auto;vertical-align:-0.256em"> by

[![Original typesetting on page 269, passage 3](../../scans/p0294/b003.png)](../../scans/p0294/b003.png)

The integral we are considering is then the limit of the sum

[![Original typesetting on page 269, passage 4](../../scans/p0294/b004.png)](../../scans/p0294/b004.png)

where the value <img class="inline-scan" src="../../scans/p0294/i005.png" alt="Original inline notation, page 269" width="60" height="79" style="width:0.699em;height:auto;vertical-align:-0.210em"> is arbitrarily selected from the <img class="inline-scan" src="../../scans/p0294/i006.png" alt="Original inline notation, page 269" width="107" height="62" style="width:1.247em;height:auto;vertical-align:-0.012em"> subinterval of the

[![Original typesetting on page 269, passage 5](../../scans/p0294/b005.png)](../../scans/p0294/b005.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0294/i007-2.png" alt="Original inline notation, page 269" width="377" height="86" style="width:4.392em;height:auto;vertical-align:-0.291em"> By the mean value theorem of the differential calculus <img class="inline-scan" src="../scans/reflow-bands/p0294/b006-0.png" alt="Printed notation, page 269" width="603" height="90" style="width:7.025em;height:auto;vertical-align:-0.283em"> where <img class="inline-scan" src="../scans/reflow-bands/p0294/b006-1.png" alt="Printed notation, page 269" width="68" height="61" style="width:0.792em;height:auto;vertical-align:-0.225em"> is a suitably chosen intermediate value of the variable <img class="inline-scan" src="../../scans/p0294/i008.png" alt="Original inline notation, page 269" width="39" height="41" style="width:0.454em;height:auto;vertical-align:-0.012em"> in the <img class="inline-scan" src="../../scans/p0294/i009.png" alt="Original inline notation, page 269" width="107" height="62" style="width:1.247em;height:auto;vertical-align:-0.012em"> subinterval of the <img class="inline-scan" src="../scans/reflow-inline/p0294/i010-1.png" alt="Original inline notation, page 269" width="466" height="64" style="width:5.429em;height:auto;vertical-align:-0.023em"> and <img class="inline-scan" src="../scans/reflow-inline/p0294/i011-1.png" alt="Original printed text, page 269" width="314" height="84" style="width:3.658em;height:auto;vertical-align:-0.233em"> denotes the inverse function of <img class="inline-scan" src="../scans/reflow-inline/p0294/i013-2.png" alt="Original printed text, page 269" width="329" height="82" style="width:3.833em;height:auto;vertical-align:-0.221em"> <b>If</b> we now select the value <img class="inline-scan" src="../../scans/p0294/i015.png" alt="Original inline notation, page 269" width="65" height="85" style="width:0.757em;height:auto;vertical-align:-0.268em"> in such a way that <img class="inline-scan" src="../scans/reflow-inline/p0294/i016-1.png" alt="Original inline notation, page 269" width="61" height="85" style="width:0.711em;height:auto;vertical-align:-0.268em"> and <img class="inline-scan" src="../scans/reflow-inline/p0294/i016-3.png" alt="Original inline notation, page 269" width="70" height="85" style="width:0.815em;height:auto;vertical-align:-0.268em"> coincide, that is, <img class="inline-scan" src="../../scans/p0294/i017.png" alt="Original inline notation, page 269" width="374" height="87" style="width:4.357em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/reflow-inline/p0294/i018-1.png" alt="Original printed text, page 269" width="393" height="90" style="width:4.579em;height:auto;vertical-align:-0.280em"> then our sum takes the form

[![Original typesetting on page 269, passage 7](../../scans/p0294/b007.png)](../../scans/p0294/b007.png)

If we here make the passage to the limit letting <img class="inline-scan" src="../../scans/p0294/i021.png" alt="Original inline notation, page 269" width="299" height="77" style="width:3.484em;height:auto;vertical-align:-0.163em"> we obtain the expression

[![Original typesetting on page 269, passage 8](../../scans/p0294/b008.png)](../../scans/p0294/b008.png)

as the limiting value, that is, as the value of the integral we are considering, in agreement with formula <img class="inline-scan" src="../../scans/p0294/i022.png" alt="Original inline notation, page 269" width="136" height="82" style="width:1.584em;height:auto;vertical-align:-0.210em"> given before.

Thus we arrive at the following result.

[![Original typesetting on page 269, passage 9](../../scans/p0294/b009.png)](../../scans/p0294/b009.png)

<img class="inline-scan" src="../scans/p0294/i023.png" alt="Original inline notation, page 269" width="21" height="30" style="width:0.286em;height:auto;vertical-align:0.286em"> The assumption that the lengths of these subintervals are all equal is by no means essential for the proof.

<img class="inline-scan" src="../../scans/p0294/i024.png" alt="Original inline notation, page 269" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.286em"> This limit exists (for <img class="inline-scan" src="../../scans/p0294/i025.png" alt="Original inline notation, page 269" width="254" height="66" style="width:3.464em;height:auto;vertical-align:-0.164em"> and is the integral, since on account of the uniform continuity of <img class="inline-scan" src="../scans/reflow-bands/p0294/b010-0.png" alt="Printed notation, page 269" width="265" height="67" style="width:3.614em;height:auto;vertical-align:-0.210em"> the greatest of the lengths <img class="inline-scan" src="../scans/reflow-bands/p0294/b010-1.png" alt="Printed notation, page 269" width="112" height="74" style="width:1.527em;height:auto;vertical-align:-0.251em"> tends to zero with <img class="inline-scan" src="../scans/reflow-bands/p0294/b010-2.png" alt="Printed notation, page 269" width="104" height="60" style="width:1.418em;height:auto;vertical-align:-0.033em">

<a id="page-295"></a>

## Page 270

[Original page](../../scans/p0295.png)

[![Original typesetting on page 270, passage 1](../../scans/p0295/b001.png)](../../scans/p0295/b001.png)

This derivation exhibits the suggestive merit of Leibnitz's notation. In order to carry out the substitution <img class="inline-scan" src="../../scans/p0295/i001.png" alt="Original inline notation, page 270" width="330" height="83" style="width:3.960em;height:auto;vertical-align:-0.240em"> we need only write <img class="inline-scan" src="../../scans/p0295/i002.png" alt="Original inline notation, page 270" width="353" height="82" style="width:4.236em;height:auto;vertical-align:-0.216em"> in place of <img class="inline-scan" src="../../scans/p0295/i003.png" alt="Original inline notation, page 270" width="102" height="76" style="width:1.224em;height:auto;vertical-align:-0.180em"> changing the limits from the original values of <img class="inline-scan" src="../../scans/p0295/i004.png" alt="Original inline notation, page 270" width="44" height="39" style="width:0.528em;height:auto;vertical-align:0.036em"> to the corresponding values of <img class="inline-scan" src="../../scans/p0295/i005.png" alt="Original inline notation, page 270" width="59" height="42" style="width:0.708em;height:auto;vertical-align:-0.024em">

<i>c</i>. <i>Examples.</i> <i>Integration Formulas</i>

With the help of the substitution rule we can in many cases evaluate

[![Original typesetting, page 270](../scans/reflow-bands/p0295/b002-0.png)](../scans/reflow-bands/p0295/b002-0.png)

stitution <img class="inline-scan" src="../scans/reflow-bands/p0295/b002-1.png" alt="Printed notation, page 270" width="315" height="86" style="width:3.780em;height:auto;vertical-align:-0.257em"> to one of the elementary integrals in our Table. Whether such substitutions exist and how to find them are questions to' which no general answer can be given; this is rather a matter in which practice and ingenuity, in contrast to systematic methods, come

[![Original typesetting on page 270, passage 3](../../scans/p0295/b003.png)](../../scans/p0295/b003.png)

using No. <img class="inline-scan" src="../../scans/p0295/i009.png" alt="Original inline notation, page 270" width="70" height="61" style="width:0.840em;height:auto;vertical-align:-0.012em"> of our Table we obtain

[![Original typesetting on page 270, passage 4](../../scans/p0295/b004.png)](../../scans/p0295/b004.png)

By the same substitution we similarly obtain

[![Original typesetting on page 270, passage 5](../../scans/p0295/b005.png)](../../scans/p0295/b005.png)

<img class="inline-scan" src="../../scans/p0295/i010.png" alt="Original inline notation, page 270" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.223em"> For the sake of brevity we again take the liberty of writing the symbols <img class="inline-scan" src="../scans/reflow-inline/p0295/i011-1.png" alt="Original inline notation, page 270" width="70" height="53" style="width:0.977em;height:auto;vertical-align:0.028em"> and <img class="inline-scan" src="../scans/reflow-inline/p0295/i011-3.png" alt="Original inline notation, page 270" width="71" height="53" style="width:0.991em;height:auto;vertical-align:0.028em"> separately, that is, <img class="inline-scan" src="../../scans/p0295/i012.png" alt="Original inline notation, page 270" width="410" height="68" style="width:5.721em;height:auto;vertical-align:-0.237em"> instead of <i>dx</i>/<i>du</i> = <i>ϕ</i>′(<i>u</i>) (cf. p. 180).

<a id="page-296"></a>

## Page 271

[Original page](../../scans/p0296.png)

formulas which occur very frequently and which can easily be verified by differentiating the right-hand side.

### 3.10 Further Examples of the Substitution Method {#chapter-03-s15}

In this section we collect a number of examples which the reader may consider carefully for practice.

[![Original typesetting on page 271, passage 1](../../scans/p0296/b001.png)](../../scans/p0296/b001.png)

In these formulas we must take either the plus sign in all three places or the minus sign in all three places.

[![Original typesetting on page 271, passage 2](../../scans/p0296/b002.png)](../../scans/p0296/b002.png)

similarly, by means of the substitution <img class="inline-scan" src="../../scans/p0296/i001.png" alt="Original inline notation, page 271" width="896" height="70" style="width:10.971em;height:auto;vertical-align:-0.147em"> we obtain

[![Original typesetting on page 271, passage 3](../../scans/p0296/b003.png)](../../scans/p0296/b003.png)

and by means of the substitution <img class="inline-scan" src="../scans/p0296/i002.png" alt="Original inline notation, page 271" width="816" height="69" style="width:9.992em;height:auto;vertical-align:-0.147em">

[![Original typesetting on page 271, passage 4](../../scans/p0296/b004.png)](../../scans/p0296/b004.png)

<img class="inline-scan" src="../../scans/p0296/i003.png" alt="Original inline notation, page 271" width="519" height="79" style="width:6.355em;height:auto;vertical-align:-0.294em"> Using the analogous substitutions <img class="inline-scan" src="../../scans/p0296/i004.png" alt="Original inline notation, page 271" width="791" height="71" style="width:9.686em;height:auto;vertical-align:-0.122em">

[![Original typesetting on page 271, passage 5](../../scans/p0296/b005.png)](../../scans/p0296/b005.png)

<a id="page-297"></a>

## Page 272

[Original page](../../scans/p0297.png)

By virtue of the substitution <img class="inline-scan" src="../scans/reflow-bands/p0297/b001-0.png" alt="Printed notation, page 272" width="1196" height="77" style="width:14.950em;height:auto;vertical-align:-0.204em"> we arrive at the two formulas

[![Original typesetting on page 272, passage 2](../../scans/p0297/b002.png)](../../scans/p0297/b002.png)

We evaluate the integral

[![Original typesetting on page 272, passage 3](../../scans/p0297/b003.png)](../../scans/p0297/b003.png)

<img class="inline-scan" src="../scans/reflow-inline/p0297/i001-1.png" alt="Original printed text, page 272" width="449" height="73" style="width:5.613em;height:auto;vertical-align:-0.188em"> so that <i>du</i> = ½ sec² (<i>x</i>/2) <i>dx</i>; the integral then becomes

[![Original typesetting on page 272, passage 4](../../scans/p0297/b004.png)](../../scans/p0297/b004.png)

If we replace <i>x</i> by <img class="inline-scan" src="../scans/reflow-inline/p0297/i004-3.png" alt="Original inline notation, page 272" width="274" height="82" style="width:3.425em;height:auto;vertical-align:-0.300em"> this formula becomes

[![Original typesetting on page 272, passage 5](../../scans/p0297/b005.png)](../../scans/p0297/b005.png)

The substitution <img class="inline-scan" src="../../scans/p0297/i005.png" alt="Original inline notation, page 272" width="229" height="55" style="width:2.863em;height:auto;vertical-align:-0.013em"> yields, if we also apply the known trigonometrical

[![Original typesetting on page 272, passage 6](../../scans/p0297/b006.png)](../../scans/p0297/b006.png)

used formulas

[![Original typesetting on page 272, passage 7](../../scans/p0297/b007.png)](../../scans/p0297/b007.png)

By the substitution <img class="inline-scan" src="../../scans/p0297/i006.png" alt="Original inline notation, page 272" width="364" height="56" style="width:4.532em;height:auto;vertical-align:-0.174em"> equivalent to <img class="inline-scan" src="../../scans/p0297/i007.png" alt="Original inline notation, page 272" width="494" height="61" style="width:6.150em;height:auto;vertical-align:-0.149em"> or, more

[![Original typesetting on page 272, passage 8](../../scans/p0297/b008.png)](../../scans/p0297/b008.png)

<a id="page-298"></a>

## Page 273

[Original page](../../scans/p0298.png)

respectively to these formulas. We thus obtain

[![Original typesetting on page 273, passage 1](../../scans/p0298/b001.png)](../../scans/p0298/b001.png)

Similarly, by the substitution <img class="inline-scan" src="../../scans/p0298/i001.png" alt="Original inline notation, page 273" width="450" height="62" style="width:5.625em;height:auto;vertical-align:-0.013em"> we obtain the formula

[![Original typesetting on page 273, passage 2](../../scans/p0298/b002.png)](../../scans/p0298/b002.png)

and by the substitution <img class="inline-scan" src="../../scans/p0298/i002.png" alt="Original inline notation, page 273" width="439" height="63" style="width:5.488em;height:auto;vertical-align:-0.025em">

[![Original typesetting on page 273, passage 3](../../scans/p0298/b003.png)](../../scans/p0298/b003.png)

The substitution <img class="inline-scan" src="../../scans/p0298/i003.png" alt="Original inline notation, page 273" width="909" height="83" style="width:11.363em;height:auto;vertical-align:-0.225em"> leads to the formulas

[![Original typesetting on page 273, passage 4](../../scans/p0298/b004.png)](../../scans/p0298/b004.png)

Finally, we consider the three integrals

[![Original typesetting on page 273, passage 5](../../scans/p0298/b005.png)](../../scans/p0298/b005.png)

where <i>m</i> and <i>n</i> are positive integers. By well-known trigonometrical formulas we can divide each of these integrals into two parts, writing

[![Original typesetting on page 273, passage 6](../../scans/p0298/b006.png)](../../scans/p0298/b006.png)

If we now make use of the substitutions <img class="inline-scan" src="../scans/reflow-inline/p0298/i005-1.png" alt="Original inline notation, page 273" width="492" height="79" style="width:6.139em;height:auto;vertical-align:-0.162em"> and <img class="inline-scan" src="../scans/reflow-inline/p0298/i005-3.png" alt="Original inline notation, page 273" width="136" height="79" style="width:1.697em;height:auto;vertical-align:-0.162em">

[![Original typesetting on page 273, passage 7](../../scans/p0298/b007.png)](../../scans/p0298/b007.png)

<a id="page-299"></a>

## Page 274

[Original page](../../scans/p0299.png)

formulas:

[![Original typesetting, page 274](../scans/reflow-bands/p0299/b001-0.png)](../scans/reflow-bands/p0299/b001-0.png)

If, in particular, we integrate from <img class="inline-scan" src="../scans/reflow-inline/p0299/i001-1.png" alt="Original inline notation, page 274" width="123" height="67" style="width:1.506em;height:auto;vertical-align:-0.171em"> to <img class="inline-scan" src="../scans/reflow-inline/p0299/i001-3.png" alt="Original inline notation, page 274" width="141" height="67" style="width:1.727em;height:auto;vertical-align:-0.171em"> we obtain from these formulas the extremely important relations

[![Original typesetting on page 274, passage 2](../../scans/p0299/b002.png)](../../scans/p0299/b002.png)

These are the *orthogonality relations* of the trigonometric functions, which we shall encounter again in Section <img class="inline-scan" src="../../scans/p0299/i002.png" alt="Original inline notation, page 274" width="159" height="63" style="width:1.947em;height:auto;vertical-align:-0.037em">

### 3.11 Integration by Parts {#chapter-03-s16}

<img class="inline-scan" src="../scans/reflow-bands/p0299/b003-0.png" alt="Printed notation, page 274" width="63" height="44" style="width:0.764em;height:auto;vertical-align:-0.016em"> <em>General Formula</em>

The second widely used method for dealing with integration problems expresses in integral form the rule for differentiating a product:

[![Original typesetting on page 274, passage 4](../../scans/p0299/b004.png)](../../scans/p0299/b004.png)

<a id="page-300"></a>

## Page 275

[Original page](../../scans/p0300.png)

The corresponding integral formula is <img class="inline-scan" src="../../scans/p0300/i001.png" alt="Original inline notation, page 275" width="383" height="85" style="width:4.551em;height:auto;vertical-align:-0.273em">

[![Original typesetting on page 275, passage 1](../../scans/p0300/b001.png)](../../scans/p0300/b001.png)

Using Leibnitz's differential notation, this becomes

[![Original typesetting on page 275, passage 2](../../scans/p0300/b002.png)](../../scans/p0300/b002.png)

This formula will be referred to as the formula for *integration by parts.* It reduces the calculation of one integral to the calculation of another integral. Since a given integrand can be regarded as a <img class="inline-scan" src="../../scans/p0300/i002.png" alt="Original inline notation, page 275" width="592" height="88" style="width:7.034em;height:auto;vertical-align:-0.285em"> in a great many different ways, this formula provides us with an effective tool for the transformation of integrals.

Written as a formula for *definite integration,* the formula for integration by parts is

[![Original typesetting on page 275, passage 3](../../scans/p0300/b003.png)](../../scans/p0300/b003.png)

This follows either directly by integrating the formula for the derivative of a product between the limits <i>a</i> and <i>b</i> or by forming the difference at the points <i>b</i> and <i>a</i> in formula <img class="inline-scan" src="../../scans/p0300/i005.png" alt="Original inline notation, page 275" width="153" height="77" style="width:1.818em;height:auto;vertical-align:-0.190em">

We can give a simple geometrical interpretation of formula <img class="inline-scan" src="../../scans/p0300/i006.png" alt="Original inline notation, page 275" width="204" height="80" style="width:2.424em;height:auto;vertical-align:-0.190em"> Let us suppose that <img class="inline-scan" src="../scans/reflow-inline/p0300/i007-1.png" alt="Original inline notation, page 275" width="300" height="84" style="width:3.564em;height:auto;vertical-align:-0.273em"> and <img class="inline-scan" src="../scans/reflow-inline/p0300/i007-3.png" alt="Original inline notation, page 275" width="292" height="84" style="width:3.469em;height:auto;vertical-align:-0.273em"> are monotonic, and that

[![Original typesetting on page 275, passage 4](../../scans/p0300/b004.png)](../../scans/p0300/b004.png)

of the first function and substitute in the second equation, thus obtaining <img class="inline-scan" src="../scans/reflow-bands/p0300/b005-0.png" alt="Printed notation, page 275" width="35" height="40" style="width:0.416em;height:auto;vertical-align:-0.017em"> as a function of <img class="inline-scan" src="../scans/reflow-bands/p0300/b005-1.png" alt="Printed notation, page 275" width="63" height="58" style="width:0.749em;height:auto;vertical-align:-0.195em"> We assume that this function is monotonic increasing. Since <img class="inline-scan" src="../scans/reflow-bands/p0300/b005-2.png" alt="Printed notation, page 275" width="1107" height="89" style="width:13.152em;height:auto;vertical-align:-0.302em"> the formula for integration by parts can be written <img class="inline-scan" src="../scans/reflow-bands/p0300/b005-3.png" alt="Printed notation, page 275" width="103" height="80" style="width:1.224em;height:auto;vertical-align:-0.219em"> the substitution rule <img class="inline-scan" src="../scans/reflow-bands/p0300/b005-4.png" alt="Printed notation, page 275" width="448" height="87" style="width:5.323em;height:auto;vertical-align:-0.302em">

[![Original typesetting, page 275](../scans/reflow-bands/p0300/b005-5.png)](../scans/reflow-bands/p0300/b005-5.png)

in agreement with the relation made clear by Fig. <img class="inline-scan" src="../../scans/p0300/i010.png" alt="Original inline notation, page 275" width="163" height="73" style="width:1.937em;height:auto;vertical-align:-0.166em">

[![Original typesetting on page 275, passage 6](../../scans/p0300/b006.png)](../../scans/p0300/b006.png)

<a id="page-301"></a>

## Page 276

[Original page](../../scans/p0301.png)

[![Figure 3.27](../scans/reflow-figures/0301-001-01.png)](../scans/reflow-figures/0301-001-01.png)

**Figure 3.27**

The following example may serve as a first illustration:

[![Original typesetting on page 276, passage 2](../../scans/p0301/b002.png)](../../scans/p0301/b002.png)

We write the integrand in this way in order to indicate that we <img class="inline-scan" src="../scans/p0301/i001.png" alt="Original inline notation, page 276" width="527" height="81" style="width:6.588em;height:auto;vertical-align:-0.313em"> <img class="inline-scan" src="../scans/reflow-bands/p0301/b003-0.png" alt="Printed notation, page 276" width="467" height="84" style="width:5.838em;height:auto;vertical-align:-0.305em"> so that we <img class="inline-scan" src="../scans/reflow-bands/p0301/b003-1.png" alt="Printed notation, page 276" width="1005" height="85" style="width:12.563em;height:auto;vertical-align:-0.318em"> Our formula then becomes

[![Original typesetting on page 276, passage 4](../../scans/p0301/b004.png)](../../scans/p0301/b004.png)

This last expression is therefore the indefinite integral of the logarithm, as may be verified at once by differentiation.

<img class="inline-scan" src="../../scans/p0301/i002.png" alt="Original inline notation, page 276" width="62" height="60" style="width:0.752em;height:auto;vertical-align:-0.024em"> *Further Examples of Integration by Parts*

[![Original typesetting on page 276, passage 5](../../scans/p0301/b005.png)](../../scans/p0301/b005.png)

In a similar way we obtain

[![Original typesetting on page 276, passage 6](../../scans/p0301/b006.png)](../../scans/p0301/b006.png)

<a id="page-302"></a>

## Page 277

[Original page](../../scans/p0302.png)

For <img class="inline-scan" src="../scans/reflow-bands/p0302/b001-0.png" alt="Printed notation, page 277" width="809" height="84" style="width:10.113em;height:auto;vertical-align:-0.330em"> we have the relation

[![Original typesetting, page 277](../scans/reflow-bands/p0302/b001-1.png)](../scans/reflow-bands/p0302/b001-1.png)

Here we must assume <img class="inline-scan" src="../scans/reflow-bands/p0302/b001-2.png" alt="Printed notation, page 277" width="742" height="61" style="width:9.275em;height:auto;vertical-align:-0.080em"> we obtain

[![Original typesetting, page 277](../scans/reflow-bands/p0302/b001-3.png)](../scans/reflow-bands/p0302/b001-3.png)

transferring the integral on the right-hand side over to the left, we have <img class="inline-scan" src="../../scans/p0302/i001.png" alt="Original inline notation, page 277" width="97" height="71" style="width:1.213em;height:auto;vertical-align:-0.175em">

[![Original typesetting on page 277, passage 2](../../scans/p0302/b002.png)](../../scans/p0302/b002.png)

The integration on the right-hand side can be performed as in <img class="inline-scan" src="../../scans/p0302/i002.png" alt="Original inline notation, page 277" width="402" height="81" style="width:5.025em;height:auto;vertical-align:-0.313em"> we thus find

[![Original typesetting on page 277, passage 3](../../scans/p0302/b003.png)](../../scans/p0302/b003.png)

In the same way we find

[![Original typesetting on page 277, passage 4](../../scans/p0302/b004.png)](../../scans/p0302/b004.png)

and many others of a similar type.

The following examples are of a somewhat different nature; here repeated integration by parts brings us back to the original integral, for which we thus

[![Original typesetting on page 277, passage 5](../scans/p0302/b005.png)](../scans/p0302/b005.png)

In this way we obtain

[![Original typesetting, page 277](../scans/reflow-bands/p0302/b006-0.png)](../scans/reflow-bands/p0302/b006-0.png)

Solving this equation for the integral <img class="inline-scan" src="../scans/reflow-bands/p0302/b006-1.png" alt="Printed notation, page 277" width="462" height="74" style="width:5.775em;height:auto;vertical-align:-0.180em">

[![Original typesetting, page 277](../scans/reflow-bands/p0302/b006-2.png)](../scans/reflow-bands/p0302/b006-2.png)

In a similar way it follows that

[![Original typesetting on page 277, passage 7](../../scans/p0302/b007.png)](../../scans/p0302/b007.png)

<a id="page-303"></a>

## Page 278

[Original page](../../scans/p0303.png)

[![Original typesetting on page 278, passage 1](../../scans/p0303/b001.png)](../../scans/p0303/b001.png)

As a last example we derive a remarkable formula expressing the sum <img class="inline-scan" src="../scans/reflow-inline/p0303/i001-1.png" alt="Original printed text, page 278" width="382" height="80" style="width:4.539em;height:auto;vertical-align:-0.273em"> as a definite integral (instead of the difference <img class="inline-scan" src="../scans/reflow-inline/p0303/i003-2.png" alt="Original printed text, page 278" width="382" height="80" style="width:4.539em;height:auto;vertical-align:-0.273em"> given by the fundamental formula). Integration by parts will be applied by introducing <img class="inline-scan" src="../scans/reflow-bands/p0303/b002-0.png" alt="Printed notation, page 278" width="1001" height="83" style="width:11.893em;height:auto;vertical-align:-0.289em"> with a constant <img class="inline-scan" src="../scans/reflow-bands/p0303/b002-1.png" alt="Printed notation, page 278" width="60" height="40" style="width:0.713em;height:auto;vertical-align:-0.028em"> at our disposal. Then we have for the indefinite integrals

[![Original typesetting on page 278, passage 3](../../scans/p0303/b003.png)](../../scans/p0303/b003.png)

and for the integral between <i>a</i> and <i>b</i>

[![Original typesetting on page 278, passage 4](../../scans/p0303/b004.png)](../../scans/p0303/b004.png)

If for arbitrary <i>a</i> and <i>b</i> we choose for <i>m</i> the mean value <img class="inline-scan" src="../scans/reflow-inline/p0303/i007-2.png" alt="Original printed text, page 278" width="500" height="74" style="width:5.941em;height:auto;vertical-align:-0.190em"> between <i>a</i> and <i>b</i>, we obtain, as the reader will easily verify

[![Original typesetting, page 278](../scans/reflow-bands/p0303/b005-0.png)](../scans/reflow-bands/p0303/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0303/b005-1.png" alt="Printed notation, page 278" width="62" height="63" style="width:0.744em;height:auto;vertical-align:-0.041em"> <em>Recursive Formulas</em>

In many cases the integrand is not only a function of the independent variable but also depends on an integer index <img class="inline-scan" src="../../scans/p0303/i009.png" alt="Original inline notation, page 278" width="70" height="55" style="width:0.832em;height:auto;vertical-align:-0.154em"> on integrating by parts we sometimes obtain, instead of the value of the integral, another similar expression in which the index <img class="inline-scan" src="../../scans/p0303/i010.png" alt="Original inline notation, page 278" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.024em"> has a smaller value. We thus might arrive after a number of steps at an integral which we can deal with by means of the Table of Integrals, <img class="inline-scan" src="../scans/p0303/i011.png" alt="Original inline notation, page 278" width="240" height="84" style="width:2.851em;height:auto;vertical-align:-0.285em"> Such a process is called *recursive.*

The following examples are illustrations: By repeated integration by parts we can calculate the trigonometrical integrals

[![Original typesetting on page 278, passage 6](../../scans/p0303/b006.png)](../../scans/p0303/b006.png)

provided that <i>m</i> and <i>n</i> are positive integers. For using <i>f</i>(<i>x</i>) = cos<sup><i>n</i>−1</sup> <i>x</i>, <img class="inline-scan" src="../scans/reflow-inline/p0303/i015-1.png" alt="Original printed text, page 278" width="431" height="84" style="width:5.120em;height:auto;vertical-align:-0.273em"> we find for the first integral that

[![Original typesetting on page 278, passage 7](../../scans/p0303/b007.png)](../../scans/p0303/b007.png)

<a id="page-304"></a>

## Page 279

[Original page](../../scans/p0304.png)

the right-hand side can be written <img class="inline-scan" src="../scans/reflow-inline/p0304/i003-1.png" alt="Original printed text, page 279" width="85" height="64" style="width:1.020em;height:auto;vertical-align:0.000em"> the form

[![Original typesetting on page 279, passage 1](../../scans/p0304/b001.png)](../../scans/p0304/b001.png)

thus a recursive relation is obtained:

[![Original typesetting on page 279, passage 2](../../scans/p0304/b002.png)](../../scans/p0304/b002.png)

This formula enables us to diminish the index in the integrand step by step until we finally arrive at the integral

[![Original typesetting on page 279, passage 3](../../scans/p0304/b003.png)](../../scans/p0304/b003.png)

depending on whether <img class="inline-scan" src="../../scans/p0304/i004.png" alt="Original inline notation, page 279" width="40" height="41" style="width:0.480em;height:auto;vertical-align:-0.012em"> is odd or even. In a similar way we obtain the analogous recursive formulas

[![Original typesetting on page 279, passage 4](../../scans/p0304/b004.png)](../../scans/p0304/b004.png)

In particular, we calculate the integrals

[![Original typesetting on page 279, passage 5](../../scans/p0304/b005.png)](../../scans/p0304/b005.png)

as we have already done by the method of substitution <img class="inline-scan" src="../../scans/p0304/i005.png" alt="Original inline notation, page 279" width="531" height="88" style="width:6.372em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 279, passage 6](../../scans/p0304/b006.png)](../../scans/p0304/b006.png)

It need hardly be mentioned that the corresponding integrals for the hyperbolic functions can be calculated in exactly the same way:

[![Original typesetting on page 279, passage 7](../../scans/p0304/b007.png)](../../scans/p0304/b007.png)

<a id="page-305"></a>

## Page 280

[Original page](../../scans/p0305.png)

Further recursive formulas are given by the following transformations:

[![Original typesetting on page 280, passage 1](../../scans/p0305/b001.png)](../../scans/p0305/b001.png)

<img class="inline-scan" src="../../scans/p0305/i001.png" alt="Original inline notation, page 280" width="57" height="41" style="width:0.721em;height:auto;vertical-align:-0.038em"> *Wallis's* ***Infinite Product for*** <img class="inline-scan" src="../../scans/p0305/i002.png" alt="Original inline notation, page 280" width="48" height="36" style="width:0.607em;height:auto;vertical-align:0.000em">

The recursive formula for the integral <img class="inline-scan" src="../scans/reflow-bands/p0305/b002-0.png" alt="Printed notation, page 280" width="364" height="91" style="width:4.412em;height:auto;vertical-align:-0.283em"> with <img class="inline-scan" src="../scans/reflow-bands/p0305/b002-1.png" alt="Printed notation, page 280" width="200" height="72" style="width:2.424em;height:auto;vertical-align:-0.125em"> leads to a fascinating expression for the number <img class="inline-scan" src="../../scans/p0305/i003.png" alt="Original inline notation, page 280" width="49" height="35" style="width:0.594em;height:auto;vertical-align:0.012em"> as an "infinite product." In the formula

[![Original typesetting on page 280, passage 3](../../scans/p0305/b003.png)](../../scans/p0305/b003.png)

we insert the limits 0 and <img class="inline-scan" src="../scans/reflow-inline/p0305/i004-3.png" alt="Original inline notation, page 280" width="137" height="83" style="width:1.661em;height:auto;vertical-align:-0.230em"> thus obtaining

[![Original typesetting on page 280, passage 4](../../scans/p0305/b004.png)](../../scans/p0305/b004.png)

If we repeatedly apply the recursive formula, we obtain, distinguishing between the cases <img class="inline-scan" src="../scans/reflow-bands/p0305/b005-0.png" alt="Printed notation, page 280" width="908" height="74" style="width:11.006em;height:auto;vertical-align:-0.139em">

[![Original typesetting, page 280](../scans/reflow-bands/p0305/b005-1.png)](../scans/reflow-bands/p0305/b005-1.png)

whence

[![Original typesetting on page 280, passage 6](../../scans/p0305/b006.png)](../../scans/p0305/b006.png)

<a id="page-306"></a>

## Page 281

[Original page](../../scans/p0306.png)

By division this yields

[![Original typesetting, page 281](../scans/reflow-bands/p0306/b001-0.png)](../scans/reflow-bands/p0306/b001-0.png)

The quotient of the two <img class="inline-scan" src="../scans/reflow-bands/p0306/b001-1.png" alt="Printed notation, page 281" width="298" height="87" style="width:3.718em;height:auto;vertical-align:-0.317em"> on the right-hand side converges to <img class="inline-scan" src="../scans/reflow-inline/p0306/i001-2.png" alt="Original inline notation, page 281" width="218" height="61" style="width:2.725em;height:auto;vertical-align:-0.025em"> increases, as we recognize from the following considerations. In the interval <img class="inline-scan" src="../scans/reflow-bands/p0306/b002-0.png" alt="Printed notation, page 281" width="476" height="84" style="width:5.950em;height:auto;vertical-align:-0.255em"> where <img class="inline-scan" src="../scans/reflow-bands/p0306/b002-1.png" alt="Printed notation, page 281" width="521" height="77" style="width:6.513em;height:auto;vertical-align:-0.180em"> we have

[![Original typesetting, page 281](../scans/reflow-bands/p0306/b002-2.png)](../scans/reflow-bands/p0306/b002-2.png)

consequently,

[![Original typesetting, page 281](../scans/reflow-bands/p0306/b002-3.png)](../scans/reflow-bands/p0306/b002-3.png)

we have

[![Original typesetting on page 281, passage 3](../../scans/p0306/b003.png)](../../scans/p0306/b003.png)

from which the above statement follows.

Consequently, the relation

[![Original typesetting, page 281](../scans/reflow-bands/p0306/b004-0.png)](../scans/reflow-bands/p0306/b004-0.png)

holds.

This product formula (due to Wallis), with its simple law <img class="inline-scan" src="../scans/p0306/i002.png" alt="Original inline notation, page 281" width="457" height="75" style="width:5.713em;height:auto;vertical-align:-0.138em"> gives a most remarkable relation between the number <img class="inline-scan" src="../../scans/p0306/i003.png" alt="Original inline notation, page 281" width="49" height="36" style="width:0.613em;height:auto;vertical-align:0.013em"> and the integers.

<em>Product</em> <img class="inline-scan" src="../scans/reflow-bands/p0306/b005-0.png" alt="Printed notation, page 281" width="279" height="114" style="width:3.282em;height:auto;vertical-align:-0.274em">

As an easy consequence we can derive an equally remarkable expression <img class="inline-scan" src="../scans/reflow-bands/p0306/b005-1.png" alt="Printed notation, page 281" width="267" height="101" style="width:3.338em;height:auto;vertical-align:-0.142em"> If we observe

[![Original typesetting, page 281](../scans/reflow-bands/p0306/b005-2.png)](../scans/reflow-bands/p0306/b005-2.png)

<a id="page-307"></a>

## Page 282

[Original page](../../scans/p0307.png)

we can write

[![Original typesetting on page 282, passage 1](../../scans/p0307/b001.png)](../../scans/p0307/b001.png)

taking the square root and then multiplying the numerator and

[![Original typesetting on page 282, passage 2](../../scans/p0307/b002.png)](../../scans/p0307/b002.png)

From this we finally obtain

[![Original typesetting on page 282, passage 3](../../scans/p0307/b003.png)](../../scans/p0307/b003.png)

a form of Wallis's product which will be of use to us later <img class="inline-scan" src="../scans/reflow-inline/p0307/i001-1.png" alt="Original inline notation, page 282" width="108" height="85" style="width:1.336em;height:auto;vertical-align:-0.309em"> Chapter 6, Appendix).

### ∗ 3.12 Integration of Rational Functions {#chapter-03-s17}

During the seventeenth and eighteenth centuries mathematicians were preoccupied with discovering classes of elementary explicit functions which could be integrated explicitly. A wealth of ingenious devices was invented and at the same time the basis for deeper understanding created. When one later realized that achieving integration of <i>all</i> explicit functions in closed form was neither an attainable nor really an important goal, the tedious technicalities which had been developed in connection with such problems were gradually <img class="inline-scan" src="../scans/p0307/i003.png" alt="Original inline notation, page 282" width="341" height="84" style="width:4.219em;height:auto;vertical-align:-0.285em"> sized. Yet, a significant general result remained:

*All rational functions* <i>R</i>(<i>x</i>) <i>of</i> <i>a</i> <i>variable</i> <i>x</i> <i>can</i> *be integrated explicitly* *in terms of the elementary integrals listed in Table* <img class="inline-scan" src="../../scans/p0307/i005.png" alt="Original inline notation, page 282" width="122" height="59" style="width:1.494em;height:auto;vertical-align:-0.012em">

This general result can be obtained much more easily in the context of the more advanced theory of functions of a complex variable. Yet, it is still <img class="inline-scan" src="../scans/p0307/i006.png" alt="Original inline notation, page 282" width="391" height="63" style="width:4.837em;height:auto;vertical-align:-0.025em"> to sketch an elementary derivation employing only real variables.

<a id="page-308"></a>

## Page 283

[Original page](../../scans/p0308.png)

The rational functions are those of the form

[![Original typesetting, page 283](../scans/reflow-bands/p0308/b001-0.png)](../scans/reflow-bands/p0308/b001-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0308/b001-1.png" alt="Printed notation, page 283" width="471" height="86" style="width:5.767em;height:auto;vertical-align:-0.286em"> are polynomials:

[![Original typesetting, page 283](../scans/reflow-bands/p0308/b001-2.png)](../scans/reflow-bands/p0308/b001-2.png)

As we recall, every polynomial can be integrated at once and its integral is itself a polynomial. We therefore need consider only those rational functions for which the denominator <img class="inline-scan" src="../../scans/p0308/i001.png" alt="Original inline notation, page 283" width="140" height="84" style="width:1.714em;height:auto;vertical-align:-0.282em"> is not a constant. Moreover, we can always assume that the degree of the numerator is less than the degree <img class="inline-scan" src="../../scans/p0308/i002.png" alt="Original inline notation, page 283" width="38" height="41" style="width:0.465em;height:auto;vertical-align:0.000em"> of the denominator. For otherwise, dividing the polynomial <i>f</i>(<i>x</i>) by the polynomial <img class="inline-scan" src="../../scans/p0308/i004.png" alt="Original inline notation, page 283" width="162" height="84" style="width:1.984em;height:auto;vertical-align:-0.294em"> we obtain a remainder of degree less than <img class="inline-scan" src="../scans/reflow-bands/p0308/b002-0.png" alt="Printed notation, page 283" width="71" height="57" style="width:0.869em;height:auto;vertical-align:-0.175em"> in other words, we can <img class="inline-scan" src="../scans/reflow-bands/p0308/b002-1.png" alt="Printed notation, page 283" width="1000" height="86" style="width:12.245em;height:auto;vertical-align:-0.310em"> where <i>q</i>(<i>x</i>) and <img class="inline-scan" src="../scans/reflow-inline/p0308/i005-4.png" alt="Original inline notation, page 283" width="126" height="87" style="width:1.543em;height:auto;vertical-align:-0.269em"> are also polynomials and <img class="inline-scan" src="../scans/reflow-inline/p0308/i006-1.png" alt="Original inline notation, page 283" width="127" height="78" style="width:1.555em;height:auto;vertical-align:-0.208em"> is <img class="inline-scan" src="../scans/reflow-inline/p0308/i006-3.png" alt="Original inline notation, page 283" width="283" height="78" style="width:3.465em;height:auto;vertical-align:-0.208em"> degree than <img class="inline-scan" src="../../scans/p0308/i007.png" alt="Original inline notation, page 283" width="59" height="41" style="width:0.722em;height:auto;vertical-align:-0.024em"> The integration <img class="inline-scan" src="../../scans/p0308/i008.png" alt="Original inline notation, page 283" width="391" height="86" style="width:4.788em;height:auto;vertical-align:-0.282em"> is then reduced to the integration of the polynomial <i>q</i>(<i>x</i>) and of the "proper" fraction <img class="inline-scan" src="../../scans/p0308/i010.png" alt="Original inline notation, page 283" width="310" height="87" style="width:3.796em;height:auto;vertical-align:-0.294em"> We notice further that the <img class="inline-scan" src="../../scans/p0308/i011.png" alt="Original inline notation, page 283" width="617" height="87" style="width:7.555em;height:auto;vertical-align:-0.269em"> can be represented as the sum of the

[![Original typesetting on page 283, passage 3](../../scans/p0308/b003.png)](../../scans/p0308/b003.png)

<b><i>a</i>.</b> <b><i>The Fundamental Types</i></b>

We proceed in steps to the integration of the most general rational function of the type <img class="inline-scan" src="../../scans/p0308/i013.png" alt="Original inline notation, page 283" width="154" height="79" style="width:1.886em;height:auto;vertical-align:-0.208em"> studying first only those functions with denominator <i>g</i>(<i>x</i>) of the particularly simple type

[![Original typesetting on page 283, passage 4](../../scans/p0308/b004.png)](../../scans/p0308/b004.png)

where <i>n</i> is any positive integer.

To this case we can then reduce the somewhat more general case in which <img class="inline-scan" src="../scans/reflow-bands/p0308/b005-0.png" alt="Printed notation, page 283" width="637" height="89" style="width:7.800em;height:auto;vertical-align:-0.299em"> a power of a linear expression <img class="inline-scan" src="../scans/reflow-bands/p0308/b005-1.png" alt="Printed notation, page 283" width="255" height="83" style="width:3.122em;height:auto;vertical-align:-0.213em">

[![Original typesetting, page 283](../scans/reflow-bands/p0308/b005-2.png)](../scans/reflow-bands/p0308/b005-2.png)

values of <img class="inline-scan" src="../../scans/p0308/i016.png" alt="Original inline notation, page 283" width="36" height="32" style="width:0.502em;height:auto;vertical-align:0.042em"> it takes values having one and the same sign, that is, if the equation <img class="inline-scan" src="../scans/reflow-bands/p0308/b006-0.png" alt="Printed notation, page 283" width="274" height="67" style="width:3.823em;height:auto;vertical-align:-0.215em"> has no real roots. For this it is necessary and sufficient that the <img class="inline-scan" src="../scans/reflow-bands/p0308/b006-1.png" alt="Printed notation, page 283" width="147" height="54" style="width:2.051em;height:auto;vertical-align:-0.020em">

[![Original typesetting, page 283](../scans/reflow-bands/p0308/b006-2.png)](../scans/reflow-bands/p0308/b006-2.png)

is one that cannot be factored into two *real* linear factors.

<a id="page-309"></a>

## Page 284

[Original page](../../scans/p0309.png)

expression. If <img class="inline-scan" src="../scans/reflow-bands/p0309/b001-0.png" alt="Printed notation, page 284" width="618" height="87" style="width:7.416em;height:auto;vertical-align:-0.257em"> we introduce <img class="inline-scan" src="../scans/reflow-bands/p0309/b001-1.png" alt="Printed notation, page 284" width="422" height="83" style="width:5.064em;height:auto;vertical-align:-0.245em"> as a new variable. Then <img class="inline-scan" src="../scans/reflow-bands/p0309/b001-2.png" alt="Printed notation, page 284" width="1077" height="86" style="width:12.924em;height:auto;vertical-align:-0.233em"> is also a linear function <img class="inline-scan" src="../../scans/p0309/i001.png" alt="Original inline notation, page 284" width="166" height="71" style="width:1.992em;height:auto;vertical-align:-0.084em"> Each numerator <img class="inline-scan" src="../../scans/p0309/i002.png" alt="Original inline notation, page 284" width="151" height="84" style="width:1.812em;height:auto;vertical-align:-0.252em"> becomes a polynomial <img class="inline-scan" src="../../scans/p0309/i003.png" alt="Original inline notation, page 284" width="143" height="85" style="width:1.716em;height:auto;vertical-align:-0.276em"> of the same degree, and consequently,

[![Original typesetting on page 284, passage 2](../../scans/p0309/b002.png)](../../scans/p0309/b002.png)

In the second case, we write

[![Original typesetting on page 284, passage 3](../../scans/p0309/b003.png)](../../scans/p0309/b003.png)

since we have assumed our expression to be quadratic and definite,

[![Original typesetting on page 284, passage 4](../../scans/p0309/b004.png)](../../scans/p0309/b004.png)

we arrive at an integral with the denominator <img class="inline-scan" src="../../scans/p0309/i004.png" alt="Original inline notation, page 284" width="587" height="83" style="width:7.044em;height:auto;vertical-align:-0.240em">

Hence in order to integrate rational functions whose denominators are powers of a linear expression or of a definite quadratic expression it is sufficient to be able to integrate the following types of functions:

[![Original typesetting on page 284, passage 5](../../scans/p0309/b005.png)](../../scans/p0309/b005.png)

We shall, in fact, see that even these types need not be treated in general, for we can reduce the integration of every rational function to the integration of the very special forms of these three functions obtained by taking <img class="inline-scan" src="../../scans/p0309/i005.png" alt="Original inline notation, page 284" width="219" height="61" style="width:2.628em;height:auto;vertical-align:0.000em"> Accordingly, we now consider the integration of the three expressions

[![Original typesetting on page 284, passage 6](../../scans/p0309/b006.png)](../../scans/p0309/b006.png)

<img class="inline-scan" src="../../scans/p0309/i006.png" alt="Original inline notation, page 284" width="60" height="62" style="width:0.735em;height:auto;vertical-align:-0.037em"> *Integration of the Fundamental Types*

[![Original typesetting on page 284, passage 7](../../scans/p0309/b007.png)](../../scans/p0309/b007.png)

in both cases the integral is again an elementary function. Functions of the third type can be integrated immediately by introducing the new variable <img class="inline-scan" src="../../scans/p0309/i008.png" alt="Original inline notation, page 284" width="382" height="73" style="width:4.584em;height:auto;vertical-align:-0.132em"> from which we obtain <img class="inline-scan" src="../scans/reflow-inline/p0309/i009-1.png" alt="Original inline notation, page 284" width="361" height="64" style="width:4.332em;height:auto;vertical-align:-0.084em"> and

[![Original typesetting on page 284, passage 8](../../scans/p0309/b008.png)](../../scans/p0309/b008.png)

<a id="page-310"></a>

## Page 285

[Original page](../../scans/p0310.png)

Finally, in order to calculate the integral

[![Original typesetting, page 285](../scans/reflow-bands/p0310/b001-0.png)](../scans/reflow-bands/p0310/b001-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0310/b001-1.png" alt="Printed notation, page 285" width="40" height="40" style="width:0.511em;height:auto;vertical-align:-0.018em"> has any value exceeding one, we make use of a recursive method: If we put

[![Original typesetting on page 285, passage 2](../../scans/p0310/b002.png)](../../scans/p0310/b002.png)

so that

[![Original typesetting on page 285, passage 3](../../scans/p0310/b003.png)](../../scans/p0310/b003.png)

we can transform the right-hand side by integrating by parts, using formula

[![Original typesetting on page 285, passage 4](../../scans/p0310/b004.png)](../../scans/p0310/b004.png)

Then, as we have just found,

[![Original typesetting on page 285, passage 5](../../scans/p0310/b005.png)](../../scans/p0310/b005.png)

and consequently, we obtain

[![Original typesetting on page 285, passage 6](../../scans/p0310/b006.png)](../../scans/p0310/b006.png)

The calculation of the integral <img class="inline-scan" src="../../scans/p0310/i001.png" alt="Original inline notation, page 285" width="62" height="68" style="width:0.791em;height:auto;vertical-align:-0.166em"> is thus reduced to that of the integral <img class="inline-scan" src="../../scans/p0310/i002.png" alt="Original inline notation, page 285" width="146" height="70" style="width:1.864em;height:auto;vertical-align:-0.204em"> If <img class="inline-scan" src="../scans/reflow-inline/p0310/i003-2.png" alt="Original printed text, page 285" width="337" height="61" style="width:4.302em;height:auto;vertical-align:-0.064em"> we apply the same process to the latter integral, and continue until we finally arrive at the expression

[![Original typesetting on page 285, passage 7](../../scans/p0310/b007.png)](../../scans/p0310/b007.png)

rational functions and the function <img class="inline-scan" src="../../scans/p0310/i008.png" alt="Original inline notation, page 285" width="298" height="49" style="width:3.804em;height:auto;vertical-align:-0.026em">

Incidentally, we could also have integrated the function <img class="inline-scan" src="../scans/reflow-inline/p0310/i009-1.png" alt="Original inline notation, page 285" width="349" height="82" style="width:4.455em;height:auto;vertical-align:-0.294em"> directly, using the substitution <img class="inline-scan" src="../scans/reflow-bands/p0310/b008-0.png" alt="Printed notation, page 285" width="333" height="62" style="width:4.251em;height:auto;vertical-align:-0.184em"> we should then have obtained <img class="inline-scan" src="../scans/reflow-bands/p0310/b008-1.png" alt="Printed notation, page 285" width="446" height="64" style="width:5.694em;height:auto;vertical-align:-0.044em"> and <img class="inline-scan" src="../scans/reflow-bands/p0310/b008-2.png" alt="Printed notation, page 285" width="635" height="78" style="width:8.106em;height:auto;vertical-align:-0.197em"> so that

[![Original typesetting, page 285](../scans/reflow-bands/p0310/b008-3.png)](../scans/reflow-bands/p0310/b008-3.png)

and we have already learned <img class="inline-scan" src="../scans/reflow-bands/p0310/b008-4.png" alt="Printed notation, page 285" width="532" height="81" style="width:6.792em;height:auto;vertical-align:-0.324em"> how to evaluate this integral.

[![Original typesetting, page 285](../scans/reflow-bands/p0310/b008-5.png)](../scans/reflow-bands/p0310/b008-5.png)

corresponding recurrence method we reduce it to the integral

[![Original typesetting on page 285, passage 9](../../scans/p0310/b009.png)](../../scans/p0310/b009.png)

<a id="page-311"></a>

## Page 286

[Original page](../../scans/p0311.png)

<img class="inline-scan" src="../scans/reflow-bands/p0311/b001-0.png" alt="Printed notation, page 286" width="57" height="44" style="width:0.720em;height:auto;vertical-align:-0.042em"> <em>Partial Fractions</em>

We are now in a position to integrate the most general rational functions. We make use of the fact that every such function can be represented as the sum of so-called <img class="inline-scan" src="../../scans/p0311/i001.png" alt="Original inline notation, page 286" width="572" height="84" style="width:6.664em;height:auto;vertical-align:-0.268em"> that is, as the sum of a polynomial and a finite number of rational functions, each one of which has either a power of a linear expression for its denominator and a constant for its numerator, or else a power of a definite quadratic expression for its denominator and a linear function for its numerator. If the degree of the numerator <img class="inline-scan" src="../../scans/p0311/i002.png" alt="Original inline notation, page 286" width="149" height="79" style="width:1.736em;height:auto;vertical-align:-0.198em"> is less than that of the denominator <img class="inline-scan" src="../../scans/p0311/i003.png" alt="Original inline notation, page 286" width="165" height="84" style="width:1.922em;height:auto;vertical-align:-0.256em"> the polynomial does not occur. We know already how to integrate each partial fraction. For according to <img class="inline-scan" src="../scans/p0311/i004.png" alt="Original inline notation, page 286" width="221" height="84" style="width:2.575em;height:auto;vertical-align:-0.268em"> the denominator can be reduced to one of the special forms <img class="inline-scan" src="../scans/reflow-bands/p0311/b002-0.png" alt="Printed notation, page 286" width="616" height="81" style="width:7.177em;height:auto;vertical-align:-0.225em"> and the fraction is then a combination of the fundamental types integrated on

[![Original typesetting on page 286, passage 3](../../scans/p0311/b003.png)](../../scans/p0311/b003.png)

We shall not give the general proof of the possibility of this resolution into partial fractions. We shall merely confine ourselves to making the statement of the theorem intelligible to the reader and to showing by examples how the resolution into partial fractions can be carried out in typical cases. In practice only comparatively simple functions are dealt with, for otherwise the computations become too cumbersome.

As we know from elementary algebra, every real polynomial <i>g</i>(<i>x</i>) can be written in the <img class="inline-scan" src="../scans/reflow-inline/p0311/i007-2.png" alt="Original printed text, page 286" width="196" height="68" style="width:2.283em;height:auto;vertical-align:-0.058em">

[![Original typesetting on page 286, passage 4](../../scans/p0311/b004.png)](../../scans/p0311/b004.png)

Here the distinct numbers <img class="inline-scan" src="../scans/p0311/i008.png" alt="Original inline notation, page 286" width="341" height="55" style="width:3.973em;height:auto;vertical-align:-0.198em"> are the real roots of the equation <img class="inline-scan" src="../../scans/p0311/i009.png" alt="Original inline notation, page 286" width="330" height="85" style="width:3.845em;height:auto;vertical-align:-0.291em"> and the positive integers <img class="inline-scan" src="../../scans/p0311/i010.png" alt="Original inline notation, page 286" width="296" height="78" style="width:3.449em;height:auto;vertical-align:-0.198em"> indicate the multiplicity of these roots; the factors <img class="inline-scan" src="../scans/reflow-bands/p0311/b005-0.png" alt="Printed notation, page 286" width="534" height="88" style="width:6.221em;height:auto;vertical-align:-0.296em"> indicate definite quadratic expressions, of which no two are the same, with conjugate complex roots, and the positive integers <img class="inline-scan" src="../../scans/p0311/i011.png" alt="Original inline notation, page 286" width="315" height="58" style="width:3.670em;height:auto;vertical-align:-0.210em"> give the multiplicity of these roots.

We assume that the denominator is either given to us in this form or that we have brought it to this form by calculating the real and imaginary roots. Let us further suppose that the numerator <i>f</i>(<i>x</i>) is of lower degree than the denominator <img class="inline-scan" src="../../scans/p0311/i013.png" alt="Original inline notation, page 286" width="404" height="85" style="width:4.707em;height:auto;vertical-align:-0.268em"> Then the theorem on resolution into partial fractions can be stated as follows: For each

[![Original typesetting on page 286, passage 7](../../scans/p0311/b007.png)](../../scans/p0311/b007.png)

<img class="inline-scan" src="../../scans/p0311/i014.png" alt="Original inline notation, page 286" width="18" height="29" style="width:0.254em;height:auto;vertical-align:0.268em"> The actual *proof* of this so-called fundamental theorem of algebra does not belong to algebra. It is achieved most easily by methods belonging to the theory of functions of a *complex variable.*

<a id="page-312"></a>

## Page 287

[Original page](../../scans/p0312.png)

[![Original typesetting on page 287, passage 1](../../scans/p0312/b001.png)](../../scans/p0312/b001.png)

one can determine an expression of the form

[![Original typesetting, page 287](../scans/reflow-bands/p0312/b002-0.png)](../scans/reflow-bands/p0312/b002-0.png)

and for each quadratic factor <img class="inline-scan" src="../scans/reflow-bands/p0312/b002-1.png" alt="Printed notation, page 287" width="761" height="82" style="width:8.866em;height:auto;vertical-align:-0.214em"> in our product which is raised to the power <img class="inline-scan" src="../../scans/p0312/i001.png" alt="Original inline notation, page 287" width="32" height="40" style="width:0.373em;height:auto;vertical-align:0.000em"> we can determine an expression of the

[![Original typesetting on page 287, passage 3](../../scans/p0312/b003.png)](../../scans/p0312/b003.png)

in such a way that the <img class="inline-scan" src="../../scans/p0312/i002.png" alt="Original inline notation, page 287" width="617" height="88" style="width:7.188em;height:auto;vertical-align:-0.280em"> is the sum of all these expressions <img class="inline-scan" src="../scans/reflow-inline/p0312/i003-2.png" alt="Original inline notation, page 287" width="394" height="85" style="width:4.590em;height:auto;vertical-align:-0.245em"> are constants). In other words, the quotient <img class="inline-scan" src="../../scans/p0312/i004.png" alt="Original inline notation, page 287" width="314" height="86" style="width:3.658em;height:auto;vertical-align:-0.233em"> can be represented as a sum of fractions, each of which belongs to one of the types integrated <img class="inline-scan" src="../scans/reflow-inline/p0312/i005-2.png" alt="Original printed text, page 287" width="253" height="86" style="width:2.948em;height:auto;vertical-align:-0.280em">

In particular cases. the decomposition into partial fractions can be done

[![Original typesetting on page 287, passage 4](../../scans/p0312/b004.png)](../../scans/p0312/b004.png)

so that

[![Original typesetting on page 287, passage 5](../../scans/p0312/b005.png)](../../scans/p0312/b005.png)

<img class="inline-scan" src="../../scans/p0312/i006.png" alt="Original inline notation, page 287" width="19" height="29" style="width:0.265em;height:auto;vertical-align:0.293em"> We give a brief sketch of a method by which the possibility of this decomposition into partial fractions can be proved without using the theory of functions of complex variables, once <img class="inline-scan" src="../scans/reflow-bands/p0312/b006-0.png" alt="Printed notation, page 287" width="127" height="73" style="width:1.772em;height:auto;vertical-align:-0.312em"> can be factored completely into linear factors. If <img class="inline-scan" src="../scans/reflow-bands/p0312/b006-1.png" alt="Printed notation, page 287" width="209" height="73" style="width:2.916em;height:auto;vertical-align:-0.339em">

[![Original typesetting, page 287](../scans/reflow-bands/p0312/b006-2.png)](../scans/reflow-bands/p0312/b006-2.png)

Continuing the process, we can keep on diminishing the degree of the power of

[![Original typesetting on page 287, passage 7](../../scans/p0312/b007.png)](../../scans/p0312/b007.png)

remaining fraction we repeat the process for some other root of <img class="inline-scan" src="../../scans/p0312/i007.png" alt="Original inline notation, page 287" width="142" height="71" style="width:1.981em;height:auto;vertical-align:-0.321em"> and do this as many times <img class="inline-scan" src="../../scans/p0312/i008.png" alt="Original inline notation, page 287" width="198" height="70" style="width:2.763em;height:auto;vertical-align:-0.265em"> has distinct factors. By doing this not only for the real but also for the complex roots, and by combining conjugate complex fractions we eventually arrive at the complete decomposition into partial fractions.

<a id="page-313"></a>

## Page 288

[Original page](../../scans/p0313.png)

[![Original typesetting on page 288, passage 1](../../scans/p0313/b001.png)](../../scans/p0313/b001.png)

quadratic expression with two real zeros <img class="inline-scan" src="../scans/reflow-inline/p0313/i001-1.png" alt="Original inline notation, page 288" width="36" height="68" style="width:0.432em;height:auto;vertical-align:-0.180em"> and <img class="inline-scan" src="../scans/reflow-inline/p0313/i001-3.png" alt="Original inline notation, page 288" width="57" height="68" style="width:0.684em;height:auto;vertical-align:-0.180em"> we have

[![Original typesetting on page 288, passage 2](../../scans/p0313/b002.png)](../../scans/p0313/b002.png)

so that

[![Original typesetting on page 288, passage 3](../../scans/p0313/b003.png)](../../scans/p0313/b003.png)

<img class="inline-scan" src="../../scans/p0313/i002.png" alt="Original inline notation, page 288" width="61" height="60" style="width:0.771em;height:auto;vertical-align:-0.025em"> *Examples of Resolution into Partial Fractions.*

*Method of Undetermined Coefficients*

[![Original typesetting, page 288](../scans/reflow-bands/p0313/b004-0.png)](../scans/reflow-bands/p0313/b004-0.png)

is any polynomial of degree <img class="inline-scan" src="../scans/reflow-bands/p0313/b004-1.png" alt="Printed notation, page 288" width="133" height="69" style="width:1.596em;height:auto;vertical-align:-0.197em"> the expression in terms of partial fractions has the simple form

[![Original typesetting on page 288, passage 5](../../scans/p0313/b005.png)](../../scans/p0313/b005.png)

We obtain explicit expressions for the coefficients <img class="inline-scan" src="../scans/reflow-inline/p0313/i003-1.png" alt="Original inline notation, page 288" width="334" height="79" style="width:4.008em;height:auto;vertical-align:-0.204em"> if we

[![Original typesetting on page 288, passage 6](../../scans/p0313/b006.png)](../../scans/p0313/b006.png)

first term on the right, and then put <img class="inline-scan" src="../../scans/p0313/i004.png" alt="Original inline notation, page 288" width="259" height="57" style="width:3.108em;height:auto;vertical-align:-0.204em"> This gives

[![Original typesetting on page 288, passage 7](../../scans/p0313/b007.png)](../../scans/p0313/b007.png)

The reader will observe from the rule for the derivative of a product that the denominator on the right is <img class="inline-scan" src="../../scans/p0313/i005.png" alt="Original inline notation, page 288" width="218" height="87" style="width:2.616em;height:auto;vertical-align:-0.288em"> that is, the derivative of the function <i>g</i>(<i>x</i>) at the point <img class="inline-scan" src="../scans/reflow-inline/p0313/i007-2.png" alt="Original printed text, page 288" width="258" height="84" style="width:3.096em;height:auto;vertical-align:-0.264em"> Similar formulas for <img class="inline-scan" src="../scans/reflow-inline/p0313/i008-2.png" alt="Original printed text, page 288" width="395" height="82" style="width:4.740em;height:auto;vertical-align:-0.228em"> obtained in this way, lead to the explicit partial fraction expansion

[![Original typesetting on page 288, passage 8](../../scans/p0313/b008.png)](../../scans/p0313/b008.png)

As a typical example of a denominator <img class="inline-scan" src="../../scans/p0313/i009.png" alt="Original inline notation, page 288" width="140" height="80" style="width:1.680em;height:auto;vertical-align:-0.264em"> with multiple roots, we consider

[![Original typesetting on page 288, passage 9](../../scans/p0313/b009.png)](../../scans/p0313/b009.png)

in accordance with <img class="inline-scan" src="../scans/p0313/i010.png" alt="Original inline notation, page 288" width="209" height="78" style="width:2.508em;height:auto;vertical-align:-0.276em"> If we multiply both sides of this equation by

[![Original typesetting on page 288, passage 10](../../scans/p0313/b010.png)](../../scans/p0313/b010.png)

<a id="page-314"></a>

## Page 289

[Original page](../../scans/p0314.png)

true for all values of <img class="inline-scan" src="../../scans/p0314/i001.png" alt="Original inline notation, page 289" width="57" height="48" style="width:0.735em;height:auto;vertical-align:-0.168em"> from which we have to determine the coefficients <img class="inline-scan" src="../../scans/p0314/i002.png" alt="Original inline notation, page 289" width="138" height="68" style="width:1.781em;height:auto;vertical-align:-0.194em"> <img class="inline-scan" src="../../scans/p0314/i003.png" alt="Original inline notation, page 289" width="50" height="37" style="width:0.645em;height:auto;vertical-align:-0.013em"> This condition cannot hold unless all the coefficients of the polynomial <img class="inline-scan" src="../scans/reflow-bands/p0314/b001-0.png" alt="Printed notation, page 289" width="998" height="77" style="width:12.877em;height:auto;vertical-align:-0.212em"> are zero; that is, we must have <img class="inline-scan" src="../scans/reflow-bands/p0314/b001-1.png" alt="Printed notation, page 289" width="283" height="63" style="width:3.652em;height:auto;vertical-align:-0.096em">

[![Original typesetting, page 289](../scans/reflow-bands/p0314/b001-2.png)](../scans/reflow-bands/p0314/b001-2.png)

resolution

[![Original typesetting on page 289, passage 2](../../scans/p0314/b002.png)](../../scans/p0314/b002.png)

Next we decompose the function <img class="inline-scan" src="../../scans/p0314/i004.png" alt="Original inline notation, page 289" width="408" height="74" style="width:5.265em;height:auto;vertical-align:-0.181em"> whose denominator has complex zeros in accordance with the equation

[![Original typesetting on page 289, passage 3](../../scans/p0314/b003.png)](../../scans/p0314/b003.png)

and therefore

[![Original typesetting, page 289](../scans/reflow-bands/p0314/b004-0.png)](../scans/reflow-bands/p0314/b004-0.png)

As a third example we consider the function <img class="inline-scan" src="../scans/reflow-bands/p0314/b004-1.png" alt="Printed notation, page 289" width="349" height="78" style="width:4.503em;height:auto;vertical-align:-0.212em"> whose integration was a challenge even in Leibnitz' time. We can represent the denominator

[![Original typesetting on page 289, passage 5](../../scans/p0314/b005.png)](../../scans/p0314/b005.png)

We know therefore that the resolution into partial fractions will have the form

[![Original typesetting, page 289](../scans/reflow-bands/p0314/b006-0.png)](../scans/reflow-bands/p0314/b006-0.png)

To determine the <img class="inline-scan" src="../scans/reflow-bands/p0314/b006-1.png" alt="Printed notation, page 289" width="708" height="80" style="width:9.135em;height:auto;vertical-align:-0.302em"> we use the equation

[![Original typesetting, page 289](../scans/reflow-bands/p0314/b006-2.png)](../scans/reflow-bands/p0314/b006-2.png)

zation into conjugate complex linear factors

[![Original typesetting, page 289](../scans/reflow-bands/p0314/b006-3.png)](../scans/reflow-bands/p0314/b006-3.png)

is one of the eighth roots of <img class="inline-scan" src="../scans/reflow-bands/p0314/b006-4.png" alt="Printed notation, page 289" width="112" height="61" style="width:1.545em;height:auto;vertical-align:-0.170em"> and a fourth root of <img class="inline-scan" src="../scans/reflow-bands/p0314/b006-5.png" alt="Printed notation, page 289" width="477" height="75" style="width:6.579em;height:auto;vertical-align:-0.294em">

<a id="page-315"></a>

## Page 290

[Original page](../../scans/p0315.png)

which is satisfied by the values

[![Original typesetting on page 290, passage 1](../../scans/p0315/b001.png)](../../scans/p0315/b001.png)

We therefore have

[![Original typesetting on page 290, passage 2](../../scans/p0315/b002.png)](../../scans/p0315/b002.png)

and, applying the method given on <img class="inline-scan" src="../scans/p0315/i001.png" alt="Original inline notation, page 290" width="220" height="76" style="width:2.750em;height:auto;vertical-align:-0.250em"> we obtain

[![Original typesetting on page 290, passage 3](../../scans/p0315/b003.png)](../../scans/p0315/b003.png)

which may easily be verified by differentiation.

The preceding examples illustrate a general method of integrating a rational function <img class="inline-scan" src="../../scans/p0315/i002.png" alt="Original inline notation, page 290" width="313" height="81" style="width:3.913em;height:auto;vertical-align:-0.313em"> We first divide and are reduced to the case where the degree <img class="inline-scan" src="../scans/p0315/i003.png" alt="Original inline notation, page 290" width="192" height="79" style="width:2.400em;height:auto;vertical-align:-0.313em"> less than that of <img class="inline-scan" src="../../scans/p0315/i004.png" alt="Original inline notation, page 290" width="65" height="60" style="width:0.813em;height:auto;vertical-align:-0.288em"> We factor <img class="inline-scan" src="../../scans/p0315/i005.png" alt="Original inline notation, page 290" width="139" height="79" style="width:1.738em;height:auto;vertical-align:-0.288em"> into linear and definite quadratic factors, grouping the product into powers of such factors. We write down the *appropriate* partial fraction representation for <img class="inline-scan" src="../scans/reflow-inline/p0315/i006-1.png" alt="Original inline notation, page 290" width="106" height="80" style="width:1.325em;height:auto;vertical-align:-0.263em"> with *indeterminate* coefficients <img class="inline-scan" src="../scans/p0315/i007.png" alt="Original inline notation, page 290" width="377" height="69" style="width:4.713em;height:auto;vertical-align:-0.163em"> Multiplying through with <i>g</i>(<i>x</i>) and <i>comparing coefficients</i> of equal powers in the resulting polynomial identity, we obtain a system of linear equations for the unknown coefficients that should just be adequate for determining those coefficients, if we really have the correct form for the partial fraction expansion. We are then ready to integrate any of the resulting partial <img class="inline-scan" src="../../scans/p0315/i017.png" alt="Original inline notation, page 290" width="392" height="83" style="width:4.900em;height:auto;vertical-align:-0.338em"> the rules discussed before.

### 3.13 Integration of Some Other Classes of Functions {#chapter-03-s18}

<img class="inline-scan" src="../scans/p0315/i018.png" alt="Original inline notation, page 290" width="63" height="41" style="width:0.779em;height:auto;vertical-align:-0.037em"> *Preliminary Remarks on the Rational*

<b><i>Representation</i><sup>1</sup> <i>of</i></b> *the Circle and the Hyperbola*

The integration of some other general classes of functions can be reduced to the integration of rational functions. We shall be able to better understand this reduction by first stating certain elementary facts about the trigonometric and hyperbolic functions. If we put <img class="inline-scan" src="../scans/p0315/i021.png" alt="Original inline notation, page 290" width="471" height="82" style="width:5.888em;height:auto;vertical-align:-0.213em"> elementary trigonometry yields the simple formulas

[![Original typesetting on page 290, passage 4](../../scans/p0315/b004.png)](../../scans/p0315/b004.png)

1 Sometimes called "uniformization."

<a id="page-316"></a>

## Page 291

[Original page](../../scans/p0316.png)

indeed, from

[![Original typesetting on page 291, passage 1](../../scans/p0316/b001.png)](../../scans/p0316/b001.png)

and from the elementary formulas

[![Original typesetting on page 291, passage 2](../../scans/p0316/b002.png)](../../scans/p0316/b002.png)

we obtain these equations. They show that <img class="inline-scan" src="../scans/reflow-inline/p0316/i001-1.png" alt="Original inline notation, page 291" width="162" height="63" style="width:1.944em;height:auto;vertical-align:-0.024em"> <i>and</i> <img class="inline-scan" src="../scans/reflow-inline/p0316/i001-3.png" alt="Original inline notation, page 291" width="179" height="63" style="width:2.148em;height:auto;vertical-align:-0.024em"> *can both be* *expressed rationally in terms of the quantity* <img class="inline-scan" src="../../scans/p0316/i002.png" alt="Original inline notation, page 291" width="413" height="82" style="width:5.109em;height:auto;vertical-align:-0.235em"> By differentiation we have

[![Original typesetting on page 291, passage 3](../../scans/p0316/b003.png)](../../scans/p0316/b003.png)

so that

[![Original typesetting, page 291](../scans/reflow-bands/p0316/b004-0.png)](../scans/reflow-bands/p0316/b004-0.png)

hence the derivative <img class="inline-scan" src="../scans/reflow-bands/p0316/b004-1.png" alt="Printed notation, page 291" width="177" height="84" style="width:2.124em;height:auto;vertical-align:-0.221em"> is also a rational expression in <img class="inline-scan" src="../scans/reflow-bands/p0316/b004-2.png" alt="Printed notation, page 291" width="47" height="55" style="width:0.564em;height:auto;vertical-align:-0.041em">

<img class="inline-scan" src="../../scans/p0316/i003.png" alt="Original inline notation, page 291" width="160" height="57" style="width:1.920em;height:auto;vertical-align:-0.012em"> geometrical representation of our formulas and their geometrical meaning are given in Fig. <img class="inline-scan" src="../../scans/p0316/i004.png" alt="Original inline notation, page 291" width="154" height="56" style="width:1.848em;height:auto;vertical-align:0.000em"> Here the circle <i>u</i>² + <i>v</i>² = 1 in a <i>u</i>,<i>v</i>-plane is shown. If <img class="inline-scan" src="../../scans/p0316/i006.png" alt="Original inline notation, page 291" width="40" height="35" style="width:0.480em;height:auto;vertical-align:0.036em"> denotes the angle <img class="inline-scan" src="../../scans/p0316/i007.png" alt="Original inline notation, page 291" width="154" height="55" style="width:1.848em;height:auto;vertical-align:-0.012em"> in the figure, then <img class="inline-scan" src="../scans/reflow-inline/p0316/i008-1.png" alt="Original inline notation, page 291" width="316" height="58" style="width:3.792em;height:auto;vertical-align:-0.024em"> and <img class="inline-scan" src="../scans/reflow-inline/p0316/i008-3.png" alt="Original inline notation, page 291" width="318" height="58" style="width:3.816em;height:auto;vertical-align:-0.024em">

The angle *OSP* with its vertex at the point *u* = −1, *v* = 0 is equal to *x*/2, by

[![Figure 3.28](../scans/reflow-figures/0316-005-01.png)](../scans/reflow-figures/0316-005-01.png)

**Figure 3.28** Parametric representation of the trigonometric functions.

<a id="page-317"></a>

## Page 292

[Original page](../../scans/p0317.png)

a theorem in elementary geometry, and we can read off the geometrical meaning of the parameter <img class="inline-scan" src="../scans/reflow-bands/p0317/b001-0.png" alt="Printed notation, page 292" width="25" height="47" style="width:0.313em;height:auto;vertical-align:-0.018em"> from the figure; <img class="inline-scan" src="../scans/reflow-bands/p0317/b001-1.png" alt="Printed notation, page 292" width="571" height="81" style="width:7.138em;height:auto;vertical-align:-0.268em"> where <img class="inline-scan" src="../scans/reflow-bands/p0317/b001-2.png" alt="Printed notation, page 292" width="54" height="55" style="width:0.675em;height:auto;vertical-align:-0.068em"> is the "projection" from <img class="inline-scan" src="../../scans/p0317/i001.png" alt="Original inline notation, page 292" width="48" height="55" style="width:0.600em;height:auto;vertical-align:-0.013em"> of the point <img class="inline-scan" src="../../scans/p0317/i002.png" alt="Original inline notation, page 292" width="52" height="53" style="width:0.650em;height:auto;vertical-align:-0.013em"> of the circle onto the <img class="inline-scan" src="../../scans/p0317/i003.png" alt="Original inline notation, page 292" width="203" height="58" style="width:2.538em;height:auto;vertical-align:-0.088em"> If the point <i>P</i> starts from <img class="inline-scan" src="../../scans/p0317/i005.png" alt="Original inline notation, page 292" width="47" height="54" style="width:0.588em;height:auto;vertical-align:0.000em"> and describes once the circle in the positive direction, that is, if <img class="inline-scan" src="../../scans/p0317/i006.png" alt="Original inline notation, page 292" width="40" height="35" style="width:0.500em;height:auto;vertical-align:0.063em"> runs through the interval from <img class="inline-scan" src="../scans/reflow-inline/p0317/i007-1.png" alt="Original inline notation, page 292" width="99" height="60" style="width:1.238em;height:auto;vertical-align:-0.163em"> to <img class="inline-scan" src="../scans/reflow-inline/p0317/i007-3.png" alt="Original inline notation, page 292" width="115" height="60" style="width:1.438em;height:auto;vertical-align:-0.163em"> the quantity <img class="inline-scan" src="../../scans/p0317/i008.png" alt="Original inline notation, page 292" width="22" height="45" style="width:0.275em;height:auto;vertical-align:-0.050em"> will run through the whole range of values from <img class="inline-scan" src="../scans/reflow-inline/p0317/i009-1.png" alt="Original inline notation, page 292" width="129" height="54" style="width:1.613em;height:auto;vertical-align:-0.100em"> to <img class="inline-scan" src="../scans/reflow-inline/p0317/i009-3.png" alt="Original inline notation, page 292" width="129" height="54" style="width:1.613em;height:auto;vertical-align:-0.100em"> exactly once. (Notice that the point <img class="inline-scan" src="../../scans/p0317/i010.png" alt="Original inline notation, page 292" width="47" height="55" style="width:0.588em;height:auto;vertical-align:0.000em"> itself corresponds to <img class="inline-scan" src="../../scans/p0317/i011.png" alt="Original inline notation, page 292" width="332" height="68" style="width:4.150em;height:auto;vertical-align:-0.163em"> We have here a representation of the general point <img class="inline-scan" src="../scans/reflow-inline/p0317/i013-2.png" alt="Original printed text, page 292" width="161" height="78" style="width:2.013em;height:auto;vertical-align:-0.275em"> of the circle <img class="inline-scan" src="../scans/reflow-inline/p0317/i014-2.png" alt="Original printed text, page 292" width="382" height="67" style="width:4.775em;height:auto;vertical-align:-0.088em"> in terms of the rational

[![Original typesetting on page 292, passage 2](../../scans/p0317/b002.png)](../../scans/p0317/b002.png)

These formulas then define a rational mapping of the <img class="inline-scan" src="../scans/p0317/i016.png" alt="Original inline notation, page 292" width="164" height="57" style="width:2.050em;height:auto;vertical-align:-0.025em"> onto the circle in the <img class="inline-scan" src="../scans/p0317/i017.png" alt="Original inline notation, page 292" width="291" height="77" style="width:3.638em;height:auto;vertical-align:-0.275em"> (which incidentally is the two-dimensional analogue of the stereographic projection of a sphere mentioned on <img class="inline-scan" src="../scans/p0317/i018.png" alt="Original inline notation, page 292" width="211" height="78" style="width:2.638em;height:auto;vertical-align:-0.300em"> At the basis of this rational representation of the circle lies obviously the identity

[![Original typesetting on page 292, passage 3](../../scans/p0317/b003.png)](../../scans/p0317/b003.png)

Curiously enough, this formula is of interest also in number theory since it

[![Original typesetting on page 292, passage 4](../../scans/p0317/b004.png)](../../scans/p0317/b004.png)

<img class="inline-scan" src="../../scans/p0317/i019.png" alt="Original inline notation, page 292" width="343" height="85" style="width:4.288em;height:auto;vertical-align:-0.300em"> which satisfy the identity <img class="inline-scan" src="../../scans/p0317/i020.png" alt="Original inline notation, page 292" width="437" height="73" style="width:5.463em;height:auto;vertical-align:-0.150em"> that is, determine a right triangle with commensurable sides. Thus <img class="inline-scan" src="../scans/reflow-inline/p0317/i023-2.png" alt="Original printed text, page 292" width="176" height="78" style="width:2.200em;height:auto;vertical-align:-0.288em"> gives rise to the well-known triple <img class="inline-scan" src="../scans/reflow-bands/p0317/b005-0.png" alt="Printed notation, page 292" width="1038" height="72" style="width:12.975em;height:auto;vertical-align:-0.180em"> we obtain <img class="inline-scan" src="../scans/reflow-bands/p0317/b005-1.png" alt="Printed notation, page 292" width="758" height="71" style="width:9.475em;height:auto;vertical-align:-0.193em"> etc. It is remarkable, and, of course, no accident, that the same algebraic identity is of significance in such diverse contexts as integration in closed form, geometry, and number theory. Linking different fields in such a manner is the typical trend in modern mathematics, although our particular example goes back to antiquity.

Similarly we may express the hyperbolic functions

[![Original typesetting, page 292](../scans/reflow-bands/p0317/b006-0.png)](../scans/reflow-bands/p0317/b006-0.png)

and <img class="inline-scan" src="../scans/reflow-bands/p0317/b006-1.png" alt="Printed notation, page 292" width="725" height="81" style="width:9.046em;height:auto;vertical-align:-0.230em"> as rational functions of a third quantity. The most obvious way is to put <img class="inline-scan" src="../scans/reflow-bands/p0317/b006-2.png" alt="Printed notation, page 292" width="253" height="73" style="width:3.163em;height:auto;vertical-align:-0.205em"> so that we have

[![Original typesetting, page 292](../scans/reflow-bands/p0317/b006-3.png)](../scans/reflow-bands/p0317/b006-3.png)

which are rational expressions for <img class="inline-scan" src="../scans/reflow-inline/p0317/i025-1.png" alt="Original inline notation, page 292" width="207" height="62" style="width:2.588em;height:auto;vertical-align:-0.013em"> and <img class="inline-scan" src="../scans/reflow-inline/p0317/i025-3.png" alt="Original inline notation, page 292" width="240" height="62" style="width:3.000em;height:auto;vertical-align:-0.013em"> Here again <img class="inline-scan" src="../../scans/p0317/i026.png" alt="Original inline notation, page 292" width="428" height="83" style="width:5.350em;height:auto;vertical-align:-0.250em"> is rational in <img class="inline-scan" src="../../scans/p0317/i027.png" alt="Original inline notation, page 292" width="58" height="37" style="width:0.725em;height:auto;vertical-align:-0.013em"> However, we obtain a closer analogy with the trigonometric functions by introducing the quantity <img class="inline-scan" src="../../scans/p0317/i028.png" alt="Original inline notation, page 292" width="118" height="49" style="width:1.475em;height:auto;vertical-align:0.025em">

[![Original typesetting, page 292](../scans/reflow-bands/p0317/b007-0.png)](../scans/reflow-bands/p0317/b007-0.png)

By differentiating <img class="inline-scan" src="../scans/reflow-bands/p0317/b007-1.png" alt="Printed notation, page 292" width="510" height="82" style="width:6.375em;height:auto;vertical-align:-0.230em"> we obtain, as in <img class="inline-scan" src="../scans/reflow-bands/p0317/b007-2.png" alt="Printed notation, page 292" width="675" height="85" style="width:8.438em;height:auto;vertical-align:-0.268em"> the rational expression

[![Original typesetting on page 292, passage 8](../../scans/p0317/b008.png)](../../scans/p0317/b008.png)

<a id="page-318"></a>

## Page 293

[Original page](../../scans/p0318.png)

[![Figure 3.29](../scans/reflow-figures/0318-001-01.png)](../scans/reflow-figures/0318-001-01.png)

**Figure 3.29** Parametric representation of the hyperbolic functions.

for the derivative <img class="inline-scan" src="../../scans/p0318/i001.png" alt="Original inline notation, page 293" width="196" height="82" style="width:2.352em;height:auto;vertical-align:-0.216em"> Here again the quantity <img class="inline-scan" src="../../scans/p0318/i002.png" alt="Original inline notation, page 293" width="23" height="50" style="width:0.276em;height:auto;vertical-align:-0.024em"> has a geometrical meaning similar to that which it has for the trigonometric functions, as we see at once from Fig. <img class="inline-scan" src="../../scans/p0318/i003.png" alt="Original inline notation, page 293" width="163" height="61" style="width:1.956em;height:auto;vertical-align:0.000em">

[![Original typesetting on page 293, passage 2](../../scans/p0318/b002.png)](../../scans/p0318/b002.png)

of the form <img class="inline-scan" src="../../scans/p0318/i004.png" alt="Original inline notation, page 293" width="831" height="75" style="width:9.972em;height:auto;vertical-align:-0.144em"> and correspond to values of <img class="inline-scan" src="../../scans/p0318/i005.png" alt="Original inline notation, page 293" width="26" height="50" style="width:0.312em;height:auto;vertical-align:0.000em"> with <img class="inline-scan" src="../scans/reflow-bands/p0318/b003-0.png" alt="Printed notation, page 293" width="256" height="80" style="width:3.072em;height:auto;vertical-align:-0.172em"> The other branch is obtained for <img class="inline-scan" src="../scans/reflow-bands/p0318/b003-1.png" alt="Printed notation, page 293" width="256" height="79" style="width:3.072em;height:auto;vertical-align:-0.196em">

We now proceed to our integration problems.

<img class="inline-scan" src="../scans/reflow-bands/p0318/b004-0.png" alt="Printed notation, page 293" width="101" height="63" style="width:1.171em;height:auto;vertical-align:0.007em"> <em>Integration</em> <img class="inline-scan" src="../scans/reflow-bands/p0318/b004-1.png" alt="Printed notation, page 293" width="593" height="79" style="width:6.873em;height:auto;vertical-align:-0.190em">

Let <img class="inline-scan" src="../scans/reflow-inline/p0318/i006-2.png" alt="Original inline notation, page 293" width="497" height="79" style="width:5.964em;height:auto;vertical-align:-0.180em"> denote an expression which is rational in the two functions <img class="inline-scan" src="../scans/reflow-inline/p0318/i007-2.png" alt="Original inline notation, page 293" width="157" height="77" style="width:1.884em;height:auto;vertical-align:-0.156em"> and <img class="inline-scan" src="../scans/reflow-inline/p0318/i007-4.png" alt="Original inline notation, page 293" width="193" height="77" style="width:2.316em;height:auto;vertical-align:-0.156em"> that is, an expression which is formed rationally from these two functions and constants, such as

[![Original typesetting on page 293, passage 5](../../scans/p0318/b005.png)](../../scans/p0318/b005.png)

<a id="page-319"></a>

## Page 294

[Original page](../../scans/p0319.png)

If we apply the substitution <img class="inline-scan" src="../../scans/p0319/i001.png" alt="Original inline notation, page 294" width="416" height="82" style="width:4.943em;height:auto;vertical-align:-0.214em"> the integral

[![Original typesetting on page 294, passage 1](../../scans/p0319/b001.png)](../../scans/p0319/b001.png)

is transformed into the integral

[![Original typesetting on page 294, passage 2](../../scans/p0319/b002.png)](../../scans/p0319/b002.png)

and under the integral sign we now have a rational function of <img class="inline-scan" src="../../scans/p0319/i002.png" alt="Original inline notation, page 294" width="42" height="50" style="width:0.499em;height:auto;vertical-align:-0.048em"> Thus we have in principle obtained the integral of our expression, since we can now perform the integration by the methods of the preceding section.

<img class="inline-scan" src="../scans/reflow-bands/p0319/b003-0.png" alt="Printed notation, page 294" width="58" height="43" style="width:0.677em;height:auto;vertical-align:-0.040em"> <em>Integration</em> <img class="inline-scan" src="../scans/reflow-bands/p0319/b003-1.png" alt="Printed notation, page 294" width="686" height="81" style="width:8.002em;height:auto;vertical-align:-0.238em">

In the same way, if <img class="inline-scan" src="../../scans/p0319/i003.png" alt="Original inline notation, page 294" width="583" height="80" style="width:6.927em;height:auto;vertical-align:-0.226em"> is an expression which is rational in terms of the hyperbolic functions <img class="inline-scan" src="../scans/reflow-inline/p0319/i004-1.png" alt="Original inline notation, page 294" width="222" height="73" style="width:2.638em;height:auto;vertical-align:-0.166em"> and <img class="inline-scan" src="../scans/reflow-inline/p0319/i004-3.png" alt="Original inline notation, page 294" width="226" height="73" style="width:2.685em;height:auto;vertical-align:-0.166em"> we can effect its integration by means of the substitution <img class="inline-scan" src="../scans/reflow-inline/p0319/i005-1.png" alt="Original inline notation, page 294" width="456" height="84" style="width:5.418em;height:auto;vertical-align:-0.261em"> Recalling

[![Original typesetting on page 294, passage 4](../../scans/p0319/b004.png)](../../scans/p0319/b004.png)

(According to a previous remark we could also have introduced <img class="inline-scan" src="../../scans/p0319/i006.png" alt="Original inline notation, page 294" width="232" height="57" style="width:2.756em;height:auto;vertical-align:-0.012em"> as a new variable and expressed <img class="inline-scan" src="../scans/reflow-inline/p0319/i007-1.png" alt="Original inline notation, page 294" width="224" height="62" style="width:2.661em;height:auto;vertical-align:-0.036em"> and <img class="inline-scan" src="../scans/reflow-inline/p0319/i007-3.png" alt="Original inline notation, page 294" width="208" height="62" style="width:2.471em;height:auto;vertical-align:-0.036em"> in terms of <img class="inline-scan" src="../../scans/p0319/i008.png" alt="Original inline notation, page 294" width="87" height="78" style="width:1.034em;height:auto;vertical-align:-0.202em"> The integration is once again reduced to that of a rational function.

[![Original typesetting on page 294, passage 5](../../scans/p0319/b005.png)](../../scans/p0319/b005.png)

Section <img class="inline-scan" src="../scans/reflow-inline/p0319/i009-2.png" alt="Original inline notation, page 294" width="181" height="63" style="width:2.150em;height:auto;vertical-align:-0.024em"> by using the substitution

[![Original typesetting, page 294](../scans/reflow-bands/p0319/b006-0.png)](../scans/reflow-bands/p0319/b006-0.png)

from this stage the transformation <img class="inline-scan" src="../scans/reflow-bands/p0319/b006-1.png" alt="Printed notation, page 294" width="395" height="83" style="width:4.693em;height:auto;vertical-align:-0.242em"> brings us to the integration of a rational function. Incidentally, we could have carried out the reduction in one step instead of two by using the substitution

[![Original typesetting, page 294](../scans/reflow-bands/p0319/b007-0.png)](../scans/reflow-bands/p0319/b007-0.png)

that is, we could have introduced <img class="inline-scan" src="../scans/reflow-bands/p0319/b007-1.png" alt="Printed notation, page 294" width="397" height="84" style="width:4.717em;height:auto;vertical-align:-0.230em"> directly as the new variable

[![Original typesetting, page 294](../scans/reflow-bands/p0319/b007-2.png)](../scans/reflow-bands/p0319/b007-2.png)

<a id="page-320"></a>

## Page 295

[Original page](../../scans/p0320.png)

[![Original typesetting on page 295, passage 1](../../scans/p0320/b001.png)](../../scans/p0320/b001.png)

<img class="inline-scan" src="../scans/reflow-inline/p0320/i001-1.png" alt="Original printed text, page 295" width="392" height="63" style="width:4.612em;height:auto;vertical-align:-0.035em"> into the type treated in Section <img class="inline-scan" src="../scans/reflow-inline/p0320/i003-2.png" alt="Original printed text, page 295" width="197" height="64" style="width:2.318em;height:auto;vertical-align:-0.035em"> Here again we can arrive at our goal directly by introducing

[![Original typesetting, page 295](../scans/reflow-bands/p0320/b002-0.png)](../scans/reflow-bands/p0320/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0320/b002-1.png" alt="Printed notation, page 295" width="104" height="80" style="width:1.196em;height:auto;vertical-align:-0.199em"> <em>Integration</em> <img class="inline-scan" src="../scans/reflow-bands/p0320/b002-2.png" alt="Printed notation, page 295" width="604" height="108" style="width:6.948em;height:auto;vertical-align:-0.199em">

[![Original typesetting, page 295](../scans/reflow-bands/p0320/b002-3.png)](../scans/reflow-bands/p0320/b002-3.png)

<img class="inline-scan" src="../../scans/p0320/i005.png" alt="Original inline notation, page 295" width="377" height="63" style="width:4.435em;height:auto;vertical-align:-0.035em"> to the type considered in Section <img class="inline-scan" src="../../scans/p0320/i006.png" alt="Original inline notation, page 295" width="497" height="85" style="width:5.847em;height:auto;vertical-align:-0.282em"> and can therefore be integrated in terms of elementary functions. Instead of the further reduction to the integral of a rational function by the substitution <img class="inline-scan" src="../scans/reflow-bands/p0320/b003-0.png" alt="Printed notation, page 295" width="822" height="86" style="width:9.671em;height:auto;vertical-align:-0.240em"> we could have reached the integral of a rational function in a single step by either of the <img class="inline-scan" src="../scans/reflow-bands/p0320/b003-1.png" alt="Printed notation, page 295" width="473" height="67" style="width:5.565em;height:auto;vertical-align:-0.029em">

[![Original typesetting, page 295](../scans/reflow-bands/p0320/b003-2.png)](../scans/reflow-bands/p0320/b003-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0320/b003-3.png" alt="Printed notation, page 295" width="104" height="78" style="width:1.196em;height:auto;vertical-align:-0.200em"> <em>Integration</em> <img class="inline-scan" src="../scans/reflow-bands/p0320/b003-4.png" alt="Printed notation, page 295" width="882" height="107" style="width:10.145em;height:auto;vertical-align:-0.200em">

[![Original typesetting, page 295](../scans/reflow-bands/p0320/b003-5.png)](../scans/reflow-bands/p0320/b003-5.png)

rational in terms of <img class="inline-scan" src="../../scans/p0320/i007.png" alt="Original inline notation, page 295" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.000em"> and the square root of an arbitrary polynomial of the second degree in <img class="inline-scan" src="../../scans/p0320/i008.png" alt="Original inline notation, page 295" width="41" height="38" style="width:0.482em;height:auto;vertical-align:0.024em"> can immediately be reduced to one of the types just treated. We write <img class="inline-scan" src="../../scans/p0320/i009.png" alt="Original inline notation, page 295" width="382" height="85" style="width:4.494em;height:auto;vertical-align:-0.271em">

[![Original typesetting, page 295](../scans/reflow-bands/p0320/b004-0.png)](../scans/reflow-bands/p0320/b004-0.png)

terms of <img class="inline-scan" src="../scans/reflow-bands/p0320/b004-1.png" alt="Printed notation, page 295" width="38" height="73" style="width:0.447em;height:auto;vertical-align:-0.122em"> is of the type of Section <img class="inline-scan" src="../scans/reflow-bands/p0320/b004-2.png" alt="Printed notation, page 295" width="188" height="65" style="width:2.212em;height:auto;vertical-align:-0.028em"> The constant <img class="inline-scan" src="../scans/reflow-bands/p0320/b004-3.png" alt="Printed notation, page 295" width="43" height="43" style="width:0.506em;height:auto;vertical-align:-0.005em"> must here be positive in order that the square root may have real values.

If <img class="inline-scan" src="../scans/reflow-bands/p0320/b005-0.png" alt="Printed notation, page 295" width="877" height="78" style="width:10.318em;height:auto;vertical-align:-0.170em"> then by way of the formula

[![Original typesetting, page 295](../scans/reflow-bands/p0320/b005-1.png)](../scans/reflow-bands/p0320/b005-1.png)

we see that the integrand was rational in <img class="inline-scan" src="../../scans/p0320/i010.png" alt="Original inline notation, page 295" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.035em"> to begin with.

<a id="page-321"></a>

## Page 296

[Original page](../../scans/p0321.png)

[![Original typesetting on page 296, passage 1](../../scans/p0321/b001.png)](../../scans/p0321/b001.png)

integral is thus reduced to the type of Section <img class="inline-scan" src="../../scans/p0321/i001.png" alt="Original inline notation, page 296" width="207" height="73" style="width:2.412em;height:auto;vertical-align:-0.163em"> if, on the other hand, <i>a</i> is negative, we write the surd in the form

[![Original typesetting on page 296, passage 2](../../scans/p0321/b002.png)](../../scans/p0321/b002.png)

and see that the integral is thus reduced to the type of Section <img class="inline-scan" src="../../scans/p0321/i003.png" alt="Original inline notation, page 296" width="205" height="64" style="width:2.388em;height:auto;vertical-align:-0.012em">

<img class="inline-scan" src="../../scans/p0321/i004.png" alt="Original inline notation, page 296" width="96" height="61" style="width:1.188em;height:auto;vertical-align:-0.037em"> *Further Examples of Reduction to Integrals of Rational Functions*

Of other types of functions which can be integrated by reduction to rational functions we shall briefly mention two: <img class="inline-scan" src="../../scans/p0321/i005.png" alt="Original inline notation, page 296" width="92" height="80" style="width:1.072em;height:auto;vertical-align:-0.198em"> rational expressions involving two different square roots <img class="inline-scan" src="../scans/reflow-bands/p0321/b003-0.png" alt="Printed notation, page 296" width="288" height="64" style="width:3.355em;height:auto;vertical-align:-0.016em"> expressions, <img class="inline-scan" src="../scans/reflow-bands/p0321/b003-1.png" alt="Printed notation, page 296" width="506" height="108" style="width:5.895em;height:auto;vertical-align:-0.202em"> <img class="inline-scan" src="../scans/reflow-bands/p0321/b003-2.png" alt="Printed notation, page 296" width="554" height="110" style="width:6.454em;height:auto;vertical-align:-0.237em"> expressions of the form <img class="inline-scan" src="../scans/reflow-bands/p0321/b003-3.png" alt="Printed notation, page 296" width="940" height="97" style="width:10.951em;height:auto;vertical-align:-0.190em"> where <img class="inline-scan" src="../scans/reflow-inline/p0321/i006-2.png" alt="Original inline notation, page 296" width="330" height="80" style="width:3.845em;height:auto;vertical-align:-0.210em"> are constants. In the first type we introduce the new variable <img class="inline-scan" src="../scans/reflow-bands/p0321/b004-0.png" alt="Printed notation, page 296" width="511" height="110" style="width:5.953em;height:auto;vertical-align:-0.238em"> so that <img class="inline-scan" src="../scans/reflow-bands/p0321/b004-1.png" alt="Printed notation, page 296" width="470" height="83" style="width:5.476em;height:auto;vertical-align:-0.203em"> and consequently

[![Original typesetting, page 296](../scans/reflow-bands/p0321/b004-2.png)](../scans/reflow-bands/p0321/b004-2.png)

which is of the type discussed in Section <img class="inline-scan" src="../../scans/p0321/i007.png" alt="Original inline notation, page 296" width="202" height="83" style="width:2.353em;height:auto;vertical-align:-0.233em">

If in the second type we introduce the new variable

[![Original typesetting on page 296, passage 5](../../scans/p0321/b005.png)](../../scans/p0321/b005.png)

and we immediately arrive at the formula

[![Original typesetting on page 296, passage 6](../../scans/p0321/b006.png)](../../scans/p0321/b006.png)

which is the integral of a rational function.

<a id="page-322"></a>

## Page 297

[Original page](../../scans/p0322.png)

<img class="inline-scan" src="../../scans/p0322/i001.png" alt="Original inline notation, page 297" width="44" height="61" style="width:0.550em;height:auto;vertical-align:-0.025em"> *Remarks on the Examples*

The preceding discussions are chiefly of theoretical interest. In complicated expressions the actual calculations would be far too involved. It is therefore expedient to take advantage, when possible, of the special form of the integrand to simplify the work. For example, to integrate <img class="inline-scan" src="../scans/reflow-bands/p0322/b001-0.png" alt="Printed notation, page 297" width="815" height="84" style="width:9.683em;height:auto;vertical-align:-0.219em"> it is better to use the substitution <img class="inline-scan" src="../scans/reflow-bands/p0322/b001-1.png" alt="Printed notation, page 297" width="331" height="55" style="width:3.933em;height:auto;vertical-align:-0.051em"> instead of that given on <img class="inline-scan" src="../scans/reflow-bands/p0322/b001-2.png" alt="Printed notation, page 297" width="1001" height="87" style="width:11.893em;height:auto;vertical-align:-0.301em"> can be expressed rationally in terms of <img class="inline-scan" src="../../scans/p0322/i002.png" alt="Original inline notation, page 297" width="198" height="66" style="width:2.352em;height:auto;vertical-align:-0.154em"> and it is therefore unnecessary to go back to <img class="inline-scan" src="../scans/reflow-inline/p0322/i003-2.png" alt="Original printed text, page 297" width="414" height="89" style="width:4.919em;height:auto;vertical-align:-0.273em"> The same is true for every expression formed rationally <img class="inline-scan" src="../scans/reflow-bands/p0322/b002-0.png" alt="Printed notation, page 297" width="1357" height="78" style="width:16.123em;height:auto;vertical-align:-0.182em"> Moreover, for the calculation of many integrals a trigonometrical form is to be preferred to a rational one, provided that the trigonometrical form can be

[![Original typesetting, page 297](../scans/reflow-bands/p0322/b003-0.png)](../scans/reflow-bands/p0322/b003-0.png)

it is better to write <img class="inline-scan" src="../scans/reflow-bands/p0322/b003-1.png" alt="Printed notation, page 297" width="327" height="66" style="width:3.885em;height:auto;vertical-align:-0.052em"> and bring it to the form <img class="inline-scan" src="../scans/reflow-bands/p0322/b003-2.png" alt="Printed notation, page 297" width="683" height="93" style="width:8.115em;height:auto;vertical-align:-0.302em"> since this can easily be treated by the recurrence method on <img class="inline-scan" src="../scans/p0322/i006.png" alt="Original inline notation, page 297" width="226" height="81" style="width:2.685em;height:auto;vertical-align:-0.273em"> (or by using the addition theorems to reduce the powers of the sine and cosine to sines and cosines of multiple angles).

[![Original typesetting on page 297, passage 4](../../scans/p0322/b004.png)](../../scans/p0322/b004.png)

instead of referring to the general theory we write

[![Original typesetting on page 297, passage 5](../../scans/p0322/b005.png)](../../scans/p0322/b005.png)

The integral then takes the form

[![Original typesetting on page 297, passage 6](../../scans/p0322/b006.png)](../../scans/p0322/b006.png)

and on introducing the new variable <img class="inline-scan" src="../../scans/p0322/i007.png" alt="Original inline notation, page 297" width="193" height="61" style="width:2.293em;height:auto;vertical-align:-0.036em"> we find [(cf. Eq. (40), p. 272)] that the value of the integral is

[![Original typesetting on page 297, passage 7](../../scans/p0322/b007.png)](../../scans/p0322/b007.png)

<a id="page-323"></a>

## Page 298

[Original page](../../scans/p0323.png)

### Part C Further Steps in the Theory of Integral Calculus {#chapter-03-s19}

[![Original typesetting on page 298, passage 1](../../scans/p0323/b001.png)](../../scans/p0323/b001.png)

### 3.14 Integrals of Elementary Functions {#chapter-03-s20}

<img class="inline-scan" src="../../scans/p0323/i001.png" alt="Original inline notation, page 298" width="63" height="41" style="width:0.788em;height:auto;vertical-align:-0.050em"> *Definition of Functions by Integrals.*

*Elliptic Integrals and Functions*

With the examples already given of types of functions which can be integrated by reduction to rational functions, we have practically exhausted the list of functions which are integrable in terms of elementary functions. Attempts to express indefinite integrals such as

[![Original typesetting on page 298, passage 3](../../scans/p0323/b003.png)](../../scans/p0323/b003.png)

in terms of elementary functions have failed; in the nineteenth century it was finally proved that it is actually impossible to carry out these integrations in terms of elementary functions.

If therefore the object of the integral calculus were to integrate functions explicitly, we should have come to a definite halt. However, such a restricted objective has no intrinsic justification; it is of an artificial nature. We know that the integral of every continuous function *exists* as a limit and is itself a continuous function of the upper limit whether or not the integral can be expressed in terms of elementary functions. The distinguishing features of the elementary functions are based on the fact that their properties are easily recognized, that their application to numerical problems is facilitated by convenient tables, or that they can easily be calculated with as great a

[![Original typesetting on page 298, passage 4](../../scans/p0323/b004.png)](../../scans/p0323/b004.png)

degree of accuracy as we please.

Whenever the integral of a function cannot be expressed by means of functions with which we are already acquainted, there is no objection to introducing this integral as a new "higher" function, which really means no more than giving the integral a name. Whether the introduction of such a new function is convenient depends on the properties which it possesses, the frequency with which it occurs, and the ease with which it can be manipulated in theory and in practice. In this

<a id="page-324"></a>

## Page 299

[Original page](../../scans/p0324.png)

sense the process of integration is a general principle for the generation of new functions.

We are already acquainted with this principle from our dealings with the elementary functions. Thus we were forced <img class="inline-scan" src="../../scans/p0324/i001.png" alt="Original inline notation, page 299" width="262" height="85" style="width:3.113em;height:auto;vertical-align:-0.285em"> to introduce the integral of <img class="inline-scan" src="../../scans/p0324/i002.png" alt="Original inline notation, page 299" width="100" height="81" style="width:1.188em;height:auto;vertical-align:-0.226em"> as a new function, which we called the logarithm and whose properties we could easily derive. We could have introduced the trigonometric functions in a similar way, making use only of the rational functions, the process of integration, and the process of inversion. For this purpose we need only take one or other of the equations

[![Original typesetting on page 299, passage 1](../../scans/p0324/b001.png)](../../scans/p0324/b001.png)

as the *definition* of the function <img class="inline-scan" src="../scans/reflow-inline/p0324/i003-1.png" alt="Original inline notation, page 299" width="306" height="63" style="width:3.636em;height:auto;vertical-align:-0.024em"> or <img class="inline-scan" src="../scans/reflow-inline/p0324/i003-3.png" alt="Original inline notation, page 299" width="291" height="63" style="width:3.457em;height:auto;vertical-align:-0.024em"> respectively, and then obtain the trigonometric functions by inversion. By this process the definition of these functions is divorced from intuitive geometry, (in particular, from the intuitive notion of "angle"), but we are left with the task of developing their properties, independently of geometry.1 (Later, in Section <img class="inline-scan" src="../../scans/p0324/i004.png" alt="Original inline notation, page 299" width="138" height="61" style="width:1.640em;height:auto;vertical-align:-0.036em"> we shall give another purely analytic discussion of the trigonometric functions.)

<img class="inline-scan" src="../scans/reflow-bands/p0324/b002-0.png" alt="Printed notation, page 299" width="288" height="87" style="width:3.527em;height:auto;vertical-align:-0.287em"> <em>Integrals</em>

The first important example which leads beyond the set of elementary functions is given by the *elliptic integrals.* These are integrals in which the integrand depends rationally on the square root of a polynomial of third or fourth degree. Among these integrals the function

[![Original typesetting on page 299, passage 3](../../scans/p0324/b003.png)](../../scans/p0324/b003.png)

has become particularly important. Its inverse function <i>s</i>(<i>u</i>) similarly plays an important <img class="inline-scan" src="../scans/p0324/i006.png" alt="Original inline notation, page 299" width="191" height="65" style="width:2.269em;height:auto;vertical-align:-0.036em"> This function <img class="inline-scan" src="../../scans/p0324/i007.png" alt="Original inline notation, page 299" width="130" height="78" style="width:1.545em;height:auto;vertical-align:-0.190em"> has been as thoroughly examined and tabulated as the elementary functions. <img class="inline-scan" src="../../scans/p0324/i008.png" alt="Original inline notation, page 299" width="26" height="36" style="width:0.309em;height:auto;vertical-align:0.356em">

[![Original typesetting on page 299, passage 4](../../scans/p0324/b004.png)](../../scans/p0324/b004.png)

<img class="inline-scan" src="../../scans/p0324/i009.png" alt="Original inline notation, page 299" width="20" height="30" style="width:0.286em;height:auto;vertical-align:0.229em"> We shall not go into the development of these ideas here. The essential step is to prove the addition theorems for the inverse functions, that is, for the sine and the tangent.

[![Original typesetting, page 299](../scans/reflow-bands/p0324/b005-0.png)](../scans/reflow-bands/p0324/b005-0.png)

<img class="inline-scan" src="../../scans/p0324/i010.png" alt="Original inline notation, page 299" width="22" height="29" style="width:0.314em;height:auto;vertical-align:0.257em"> The function <img class="inline-scan" src="../../scans/p0324/i011.png" alt="Original inline notation, page 299" width="127" height="63" style="width:1.814em;height:auto;vertical-align:-0.214em"> one of the so-called *Jacobian elliptic* <img class="inline-scan" src="../../scans/p0324/i012.png" alt="Original inline notation, page 299" width="291" height="72" style="width:4.157em;height:auto;vertical-align:-0.286em"> is usually denoted by the symbol <img class="inline-scan" src="../../scans/p0324/i013.png" alt="Original inline notation, page 299" width="119" height="37" style="width:1.700em;height:auto;vertical-align:-0.043em"> to indicate that it is a generalization of the ordinary sine-function.

<a id="page-325"></a>

## Page 300

[Original page](../../scans/p0325.png)

It is the prototype of the so-called *elliptic functions* which occupy a central position in the theory of functions of a complex variable and occur in many physical applications (for example, in connection with the

[![Original typesetting on page 300, passage 1](../../scans/p0325/b001.png)](../../scans/p0325/b001.png)

The name "elliptic integral" arises from the fact that such integrals enter into the problem of determining the length of an <img class="inline-scan" src="../../scans/p0325/i001.png" alt="Original inline notation, page 300" width="108" height="44" style="width:1.309em;height:auto;vertical-align:-0.048em"> of an ellipse

[![Original typesetting on page 300, passage 2](../../scans/p0325/b002.png)](../../scans/p0325/b002.png)

We point out further that integrals which at first glance have quite a different appearance turn out to be elliptic integrals after a simple substitution.

[![Original typesetting on page 300, passage 3](../../scans/p0325/b003.png)](../../scans/p0325/b003.png)

is transformed by means of the substitution <img class="inline-scan" src="../../scans/p0325/i002.png" alt="Original inline notation, page 300" width="376" height="73" style="width:4.852em;height:auto;vertical-align:-0.194em"> into the integral

[![Original typesetting on page 300, passage 4](../../scans/p0325/b004.png)](../../scans/p0325/b004.png)

the integral

[![Original typesetting on page 300, passage 5](../../scans/p0325/b005.png)](../../scans/p0325/b005.png)

by means of the substitution <img class="inline-scan" src="../scans/reflow-inline/p0325/i003-1.png" alt="Original inline notation, page 300" width="302" height="58" style="width:3.897em;height:auto;vertical-align:-0.026em"> becomes

[![Original typesetting on page 300, passage 6](../../scans/p0325/b006.png)](../../scans/p0325/b006.png)

and finally the integral

[![Original typesetting on page 300, passage 7](../../scans/p0325/b007.png)](../../scans/p0325/b007.png)

<img class="inline-scan" src="../../scans/p0325/i004.png" alt="Original inline notation, page 300" width="60" height="60" style="width:0.720em;height:auto;vertical-align:-0.048em"> *On Differentiation and Integration*

Another remark on the relation between differentiation and integration should be inserted. Differentiation may be considered a more elementary process than integration, because it does not lead us out of the domain of "known" functions. On the other hand, we must remember that the differentiability of an arbitrary continuous function is by no means a foregone conclusion but a stringent assumption. In fact, as we have seen, there are continuous functions which are not differentiable at certain isolated points, whereas since Weierstrass'

<a id="page-326"></a>

## Page 301

[Original page](../../scans/p0326.png)

time many examples of continuous functions have been constructed which do not possess a derivative <img class="inline-scan" src="../scans/p0326/i001.png" alt="Original inline notation, page 301" width="383" height="85" style="width:4.462em;height:auto;vertical-align:-0.268em"> In contrast, even though integration in terms of elementary functions is generally not possible, we are certain at least that the integral of a continuous function exists.

Taken all in all, integration and differentiation cannot be contrasted simply as more elementary and less elementary operations; from some points of view the former and from other points of view the latter could be thought of as more elementary.

Insofar as the concept of integral is concerned, we shall free ourselves in the next section from the assumption that the integrand is everywhere continuous; we shall see that it may be extended to wide classes of functions which have discontinuities.

### 3.15 Extension of the Concept of Integral {#chapter-03-s21}

<img class="inline-scan" src="../../scans/p0326/i002.png" alt="Original inline notation, page 301" width="62" height="41" style="width:0.752em;height:auto;vertical-align:-0.036em"> *Introduction. Definition of "Improper" Integrals*

[![Original typesetting on page 301, passage 2](../../scans/p0326/b002.png)](../../scans/p0326/b002.png)

based on a subdivision of the interval <img class="inline-scan" src="../scans/reflow-inline/p0326/i003-1.png" alt="Original inline notation, page 301" width="171" height="78" style="width:1.992em;height:auto;vertical-align:-0.186em"> into <i>n</i> subintervals of lengths <img class="inline-scan" src="../scans/reflow-inline/p0326/i004-2.png" alt="Original inline notation, page 301" width="119" height="87" style="width:1.386em;height:auto;vertical-align:-0.280em"> and a choice of intermediate points <img class="inline-scan" src="../../scans/p0326/i005.png" alt="Original inline notation, page 301" width="60" height="80" style="width:0.699em;height:auto;vertical-align:-0.198em"> in those subintervals. If the sequences <img class="inline-scan" src="../../scans/p0326/i006.png" alt="Original inline notation, page 301" width="84" height="77" style="width:0.979em;height:auto;vertical-align:-0.210em"> tend to the same limit <img class="inline-scan" src="../scans/p0326/i007.png" alt="Original inline notation, page 301" width="129" height="86" style="width:1.503em;height:auto;vertical-align:-0.210em"> for any sequence of subdivisions and intermediate points, as long as the largest value <img class="inline-scan" src="../scans/reflow-inline/p0326/i008-1.png" alt="Original inline notation, page 301" width="119" height="81" style="width:1.387em;height:auto;vertical-align:-0.186em"> tends

[![Original typesetting on page 301, passage 3](../../scans/p0326/b003.png)](../../scans/p0326/b003.png)

exist when <img class="inline-scan" src="../../scans/p0326/i009.png" alt="Original inline notation, page 301" width="150" height="80" style="width:1.748em;height:auto;vertical-align:-0.233em"> is continuous in <img class="inline-scan" src="../../scans/p0326/i010.png" alt="Original inline notation, page 301" width="195" height="78" style="width:2.272em;height:auto;vertical-align:-0.186em"> However, we are often confronted with the need for defining an integral <img class="inline-scan" src="../../scans/p0326/i011.png" alt="Original inline notation, page 301" width="347" height="78" style="width:4.043em;height:auto;vertical-align:-0.198em"> is not defined, or not continuous, in all points of the closed interval <i>I</i> or when the interval of integration extends to infinity. We would wish, for example, to attach an appropriate meaning to expressions such as

[![Original typesetting on page 301, passage 4](../../scans/p0326/b004.png)](../../scans/p0326/b004.png)

1 Compare <img class="inline-scan" src="../scans/reflow-inline/p0326/i017-3.png" alt="Original inline notation, page 301" width="359" height="73" style="width:4.963em;height:auto;vertical-align:-0.318em"> *The Theory of Functions,* Oxford, <img class="inline-scan" src="../scans/reflow-inline/p0326/i018-1.png" alt="Original inline notation, page 301" width="151" height="63" style="width:2.087em;height:auto;vertical-align:-0.138em"> Sections <img class="inline-scan" src="../scans/reflow-inline/p0326/i018-3.png" alt="Original inline notation, page 301" width="146" height="63" style="width:2.018em;height:auto;vertical-align:-0.138em"> to

[![Original typesetting on page 301, passage 5](../../scans/p0326/b005.png)](../../scans/p0326/b005.png)

<a id="page-327"></a>

## Page 302

[Original page](../../scans/p0327.png)

We first of all extend the concept of the integral to functions that are continuous in <img class="inline-scan" src="../scans/reflow-inline/p0327/i002-1.png" alt="Original printed text, page 302" width="130" height="87" style="width:1.560em;height:auto;vertical-align:-0.264em"> open interval <img class="inline-scan" src="../scans/reflow-inline/p0327/i002-3.png" alt="Original printed text, page 302" width="179" height="87" style="width:2.148em;height:auto;vertical-align:-0.264em"> but are not necessarily defined or continuous at the endpoints <img class="inline-scan" src="../scans/reflow-bands/p0327/b001-0.png" alt="Printed notation, page 302" width="151" height="76" style="width:1.812em;height:auto;vertical-align:-0.172em"> For any numbers <img class="inline-scan" src="../scans/reflow-bands/p0327/b001-1.png" alt="Printed notation, page 302" width="131" height="77" style="width:1.572em;height:auto;vertical-align:-0.196em"> with <img class="inline-scan" src="../scans/reflow-bands/p0327/b001-2.png" alt="Printed notation, page 302" width="310" height="65" style="width:3.720em;height:auto;vertical-align:-0.136em">

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b001-3.png)](../scans/reflow-bands/p0327/b001-3.png)

and continuous in <img class="inline-scan" src="../../scans/p0327/i005.png" alt="Original inline notation, page 302" width="178" height="78" style="width:2.136em;height:auto;vertical-align:-0.204em"> with the possible exception of a finite number of intermediate points <img class="inline-scan" src="../scans/reflow-bands/p0327/b002-0.png" alt="Printed notation, page 302" width="651" height="87" style="width:7.812em;height:auto;vertical-align:-0.317em"> is continuous in each of the

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b002-1.png)](../scans/reflow-bands/p0327/b002-1.png)

sum of the improper integrals over the subintervals, provided each of

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b003-0.png)](../scans/reflow-bands/p0327/b003-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0327/b003-1.png" alt="Printed notation, page 302" width="172" height="45" style="width:2.064em;height:auto;vertical-align:-0.064em"> and <em>bounded</em> in the open interval <img class="inline-scan" src="../scans/reflow-bands/p0327/b003-2.png" alt="Printed notation, page 302" width="201" height="82" style="width:2.412em;height:auto;vertical-align:-0.232em"> For example, the integral

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b003-3.png)](../scans/reflow-bands/p0327/b003-3.png)

converges. To prove this general statement we may assume, for brevity, that <img class="inline-scan" src="../scans/reflow-bands/p0327/b004-0.png" alt="Printed notation, page 302" width="59" height="87" style="width:0.708em;height:auto;vertical-align:-0.304em"> is continuous at <img class="inline-scan" src="../scans/reflow-bands/p0327/b004-1.png" alt="Printed notation, page 302" width="60" height="77" style="width:0.720em;height:auto;vertical-align:-0.172em"> but not necessarily at <img class="inline-scan" src="../scans/reflow-bands/p0327/b004-2.png" alt="Printed notation, page 302" width="61" height="44" style="width:0.732em;height:auto;vertical-align:-0.016em"> Then by definition

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b004-3.png)](../scans/reflow-bands/p0327/b004-3.png)

bound for <img class="inline-scan" src="../scans/reflow-inline/p0327/i006-1.png" alt="Original inline notation, page 302" width="97" height="93" style="width:1.164em;height:auto;vertical-align:-0.372em"> and <img class="inline-scan" src="../scans/reflow-inline/p0327/i006-3.png" alt="Original inline notation, page 302" width="77" height="93" style="width:0.924em;height:auto;vertical-align:-0.372em"> a sequence tending to <img class="inline-scan" src="../scans/p0327/i007.png" alt="Original inline notation, page 302" width="60" height="54" style="width:0.720em;height:auto;vertical-align:-0.156em"> we have by the mean

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b005-0.png)](../scans/reflow-bands/p0327/b005-0.png)

As a matter of fact, <img class="inline-scan" src="../scans/reflow-bands/p0327/b005-1.png" alt="Printed notation, page 302" width="262" height="87" style="width:3.144em;height:auto;vertical-align:-0.281em"> is continuous and bounded in <img class="inline-scan" src="../scans/reflow-bands/p0327/b005-2.png" alt="Printed notation, page 302" width="180" height="80" style="width:2.160em;height:auto;vertical-align:-0.161em"> we

[![Original typesetting, page 302](../scans/reflow-bands/p0327/b005-3.png)](../scans/reflow-bands/p0327/b005-3.png)

directly as a "proper" integral defined as the limit of Riemann sums. It is easily seen that for continuous bounded <i>f</i> both definitions apply and lead to the same value, independently of the choice <img class="inline-scan" src="../../scans/p0327/i012.png" alt="Original inline notation, page 302" width="550" height="87" style="width:6.600em;height:auto;vertical-align:-0.264em">

<a id="page-328"></a>

## Page 303

[Original page](../../scans/p0328.png)

The same is true more generally for bounded functions that are defined and continuous in <img class="inline-scan" src="../../scans/p0328/i001.png" alt="Original inline notation, page 303" width="178" height="82" style="width:2.074em;height:auto;vertical-align:-0.186em"> with the possible exception of a finite number of points. In particular, <math><msubsup><mo>∫</mo><mi>a</mi><mi>b</mi></msubsup><mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mi>d</mi><mi>x</mi></math> always exists when *f* is continuous except for a finite number of jump discontinuities. Altogether convergence of the improper integral of a function over a finite interval

[![Figure 3.30](../scans/reflow-figures/0328-001-01.png)](../scans/reflow-figures/0328-001-01.png)

**Figure 3.30** Integral of a function with discontinuities.

[![Original typesetting on page 303, passage 2](../../scans/p0328/b002.png)](../../scans/p0328/b002.png)

We note that the geometrical interpretation of the integral as the area under the curve is unchanged from the interpretation for a continuous <img class="inline-scan" src="../scans/reflow-bands/p0328/b003-0.png" alt="Printed notation, page 303" width="458" height="86" style="width:5.336em;height:auto;vertical-align:-0.249em">

<img class="inline-scan" src="../../scans/p0328/i002.png" alt="Original inline notation, page 303" width="60" height="63" style="width:0.735em;height:auto;vertical-align:-0.037em"> *Functions with Infinite Discontinuities*

[![Original typesetting on page 303, passage 4](../../scans/p0328/b004.png)](../../scans/p0328/b004.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0328/i003-2.png" alt="Original inline notation, page 303" width="36" height="58" style="width:0.460em;height:auto;vertical-align:-0.013em"> is a positive number. The integrand <img class="inline-scan" src="../../scans/p0328/i004.png" alt="Original inline notation, page 303" width="125" height="72" style="width:1.596em;height:auto;vertical-align:-0.191em"> becomes infinite for <img class="inline-scan" src="../../scans/p0328/i005.png" alt="Original inline notation, page 303" width="212" height="56" style="width:2.706em;height:auto;vertical-align:-0.026em"> We therefore must define <img class="inline-scan" src="../../scans/p0328/i006.png" alt="Original inline notation, page 303" width="45" height="55" style="width:0.574em;height:auto;vertical-align:0.000em"> by taking the integral <img class="inline-scan" src="../../scans/p0328/i007.png" alt="Original inline notation, page 303" width="68" height="75" style="width:0.868em;height:auto;vertical-align:-0.281em"> from the positive limit <img class="inline-scan" src="../../scans/p0328/i008.png" alt="Original inline notation, page 303" width="31" height="34" style="width:0.396em;height:auto;vertical-align:0.013em">

<a id="page-329"></a>

## Page 304

[Original page](../../scans/p0329.png)

to the limit <img class="inline-scan" src="../../scans/p0329/i001.png" alt="Original inline notation, page 304" width="50" height="67" style="width:0.638em;height:auto;vertical-align:-0.140em"> and finally letting" tend to zero. According to the elementary rules of integration, we obtain, provided <img class="inline-scan" src="../scans/p0329/i002.png" alt="Original inline notation, page 304" width="209" height="68" style="width:2.668em;height:auto;vertical-align:-0.191em">

[![Original typesetting on page 304, passage 1](../../scans/p0329/b001.png)](../../scans/p0329/b001.png)

We immediately recognize the following possibilities: <img class="inline-scan" src="../scans/p0329/i003.png" alt="Original inline notation, page 304" width="148" height="69" style="width:1.889em;height:auto;vertical-align:-0.179em"> is greater than <img class="inline-scan" src="../../scans/p0329/i004.png" alt="Original inline notation, page 304" width="58" height="66" style="width:0.740em;height:auto;vertical-align:-0.166em"> then for" <img class="inline-scan" src="../../scans/p0329/i005.png" alt="Original inline notation, page 304" width="126" height="54" style="width:1.609em;height:auto;vertical-align:0.013em"> the right-hand side tends to infinity. <img class="inline-scan" src="../scans/p0329/i006.png" alt="Original inline notation, page 304" width="163" height="69" style="width:2.081em;height:auto;vertical-align:-0.179em"> is less than <img class="inline-scan" src="../../scans/p0329/i007.png" alt="Original inline notation, page 304" width="58" height="66" style="width:0.740em;height:auto;vertical-align:-0.153em">

[![Original typesetting on page 304, passage 2](../../scans/p0329/b002.png)](../../scans/p0329/b002.png)

therefore, we shall simply have to take this limiting value as the integral

[![Original typesetting, page 304](../scans/reflow-bands/p0329/b003-0.png)](../scans/reflow-bands/p0329/b003-0.png)

not exist or <em>diverges.</em> <img class="inline-scan" src="../scans/reflow-bands/p0329/b003-1.png" alt="Printed notation, page 304" width="89" height="73" style="width:1.136em;height:auto;vertical-align:-0.184em"> In the third case, where <img class="inline-scan" src="../scans/reflow-bands/p0329/b003-2.png" alt="Printed notation, page 304" width="212" height="69" style="width:2.706em;height:auto;vertical-align:-0.184em"> the integral is equal to <img class="inline-scan" src="../scans/reflow-bands/p0329/b003-3.png" alt="Printed notation, page 304" width="212" height="80" style="width:2.706em;height:auto;vertical-align:-0.273em"> and therefore for" <img class="inline-scan" src="../scans/reflow-bands/p0329/b003-4.png" alt="Printed notation, page 304" width="126" height="57" style="width:1.609em;height:auto;vertical-align:-0.005em"> does not approach a limit, but tends

[![Original typesetting, page 304](../scans/reflow-bands/p0329/b003-5.png)](../scans/reflow-bands/p0329/b003-5.png)

Another example for an integrand with an infinite discontinuity is given by

[![Original typesetting on page 304, passage 4](../../scans/p0329/b004.png)](../../scans/p0329/b004.png)

For" <img class="inline-scan" src="../scans/reflow-inline/p0329/i008-2.png" alt="Original inline notation, page 304" width="143" height="68" style="width:1.826em;height:auto;vertical-align:-0.153em"> the right-hand side converges to the limit, <img class="inline-scan" src="../../scans/p0329/i009.png" alt="Original inline notation, page 304" width="128" height="73" style="width:1.634em;height:auto;vertical-align:-0.191em"> this therefore is the value of the integral

[![Original typesetting on page 304, passage 5](../../scans/p0329/b005.png)](../../scans/p0329/b005.png)

although the integrand becomes infinite at the point <img class="inline-scan" src="../../scans/p0329/i010.png" alt="Original inline notation, page 304" width="211" height="56" style="width:2.694em;height:auto;vertical-align:0.013em">

<i>c</i>. <i>Interpretation</i> <i>as Areas</i>

Improper integrals can be interpreted as areas of regions extending to infinity defined by means of a passage to the limit from bounded regions. For example, the preceding results for the function <img class="inline-scan" src="../../scans/p0329/i013.png" alt="Original inline notation, page 304" width="127" height="73" style="width:1.621em;height:auto;vertical-align:-0.179em"> assert that the area bounded <img class="inline-scan" src="../scans/reflow-inline/p0329/i014-2.png" alt="Original printed text, page 304" width="81" height="84" style="width:1.034em;height:auto;vertical-align:-0.357em"> the <img class="inline-scan" src="../scans/reflow-inline/p0329/i014-4.png" alt="Original printed text, page 304" width="212" height="84" style="width:2.706em;height:auto;vertical-align:-0.357em"> the line <img class="inline-scan" src="../scans/reflow-inline/p0329/i015-2.png" alt="Original printed text, page 304" width="212" height="68" style="width:2.706em;height:auto;vertical-align:-0.140em"> the line <img class="inline-scan" src="../scans/reflow-inline/p0329/i016-2.png" alt="Original printed text, page 304" width="202" height="68" style="width:2.579em;height:auto;vertical-align:-0.128em"> and the curve <img class="inline-scan" src="../scans/reflow-inline/p0329/i017-2.png" alt="Original printed text, page 304" width="289" height="73" style="width:3.689em;height:auto;vertical-align:-0.140em"> tends to a finite limit as <img class="inline-scan" src="../scans/p0329/i018.png" alt="Original inline notation, page 304" width="203" height="66" style="width:2.591em;height:auto;vertical-align:-0.140em"> provided that <img class="inline-scan" src="../scans/p0329/i019.png" alt="Original inline notation, page 304" width="208" height="66" style="width:2.655em;height:auto;vertical-align:-0.102em"> and that it tends to infinity if <img class="inline-scan" src="../scans/p0329/i020.png" alt="Original inline notation, page 304" width="208" height="63" style="width:2.655em;height:auto;vertical-align:-0.128em"> This fact may be simply expressed as follows: The area between the <img class="inline-scan" src="../scans/reflow-inline/p0329/i021-1.png" alt="Original inline notation, page 304" width="212" height="69" style="width:2.706em;height:auto;vertical-align:-0.166em"> the <img class="inline-scan" src="../scans/reflow-inline/p0329/i021-3.png" alt="Original inline notation, page 304" width="213" height="69" style="width:2.719em;height:auto;vertical-align:-0.166em"> the curve <img class="inline-scan" src="../../scans/p0329/i022.png" alt="Original inline notation, page 304" width="306" height="72" style="width:3.906em;height:auto;vertical-align:-0.191em"> and the line <img class="inline-scan" src="../../scans/p0329/i023.png" alt="Original inline notation, page 304" width="185" height="54" style="width:2.362em;height:auto;vertical-align:0.038em"> is finite

[![Original typesetting on page 304, passage 6](../../scans/p0329/b006.png)](../../scans/p0329/b006.png)

Intuition can, of course, give us no reliable information about the finiteness or infiniteness of the area of a region stretching to infinity. Figure <img class="inline-scan" src="../../scans/p0329/i024.png" alt="Original inline notation, page 304" width="123" height="56" style="width:1.570em;height:auto;vertical-align:0.051em"> illustrates the fact that for <img class="inline-scan" src="../scans/p0329/i025.png" alt="Original inline notation, page 304" width="181" height="59" style="width:2.311em;height:auto;vertical-align:-0.064em"> the area under our curve remains finite, whereas for <img class="inline-scan" src="../scans/p0329/i026.png" alt="Original inline notation, page 304" width="183" height="63" style="width:2.336em;height:auto;vertical-align:-0.128em"> it is infinite, a fact which is certainly not suggested by geometrical intuition.

[![Original typesetting on page 304, passage 7](../../scans/p0329/b007.png)](../../scans/p0329/b007.png)

<a id="page-330"></a>

## Page 305

[Original page](../../scans/p0330.png)

[![Figure 3.31](../scans/reflow-figures/0330-001-01.png)](../scans/reflow-figures/0330-001-01.png)

**Figure 3.31** To illustrate the convergence or divergence of improper integrals.

#### d. Tests for Convergence

To check the convergence of an integral of a function *f*(*x*) with an infinite discontinuity at the point *x* = *b* we can often use the following criterion.

Let the function <img class="inline-scan" src="../scans/p0330/i001.png" alt="Original inline notation, page 305" width="142" height="80" style="width:1.813em;height:auto;vertical-align:-0.306em"> be continuous in the interval <img class="inline-scan" src="../scans/p0330/i002.png" alt="Original inline notation, page 305" width="363" height="68" style="width:4.634em;height:auto;vertical-align:-0.166em"> and let

[![Original typesetting, page 305](../scans/reflow-bands/p0330/b002-0.png)](../scans/reflow-bands/p0330/b002-0.png)

positive number <img class="inline-scan" src="../scans/reflow-bands/p0330/b002-1.png" alt="Printed notation, page 305" width="44" height="50" style="width:0.562em;height:auto;vertical-align:-0.184em"> less than <img class="inline-scan" src="../scans/reflow-bands/p0330/b002-2.png" alt="Printed notation, page 305" width="24" height="57" style="width:0.306em;height:auto;vertical-align:-0.044em"> and a fixed number <img class="inline-scan" src="../scans/reflow-bands/p0330/b002-3.png" alt="Printed notation, page 305" width="83" height="56" style="width:1.060em;height:auto;vertical-align:-0.056em"> independent of <img class="inline-scan" src="../scans/reflow-bands/p0330/b002-4.png" alt="Printed notation, page 305" width="59" height="52" style="width:0.753em;height:auto;vertical-align:-0.197em"> such that everywhere in the interval <img class="inline-scan" src="../scans/reflow-inline/p0330/i004-2.png" alt="Original printed text, page 305" width="346" height="66" style="width:4.417em;height:auto;vertical-align:-0.128em"> the inequality <img class="inline-scan" src="../scans/reflow-inline/p0330/i005-2.png" alt="Original printed text, page 305" width="673" height="81" style="width:8.592em;height:auto;vertical-align:-0.306em"> is true; in other words, <img class="inline-scan" src="../scans/reflow-bands/p0330/b003-0.png" alt="Printed notation, page 305" width="252" height="80" style="width:3.252em;height:auto;vertical-align:-0.301em"> <em>point</em> <img class="inline-scan" src="../scans/reflow-bands/p0330/b003-1.png" alt="Printed notation, page 305" width="739" height="82" style="width:9.535em;height:auto;vertical-align:-0.314em"> <em>becomes infinite</em> <img class="inline-scan" src="../scans/reflow-bands/p0330/b003-2.png" alt="Printed notation, page 305" width="129" height="80" style="width:1.665em;height:auto;vertical-align:-0.315em"> <em>lower order than</em> <img class="inline-scan" src="../scans/reflow-bands/p0330/b003-3.png" alt="Printed notation, page 305" width="97" height="58" style="width:1.252em;height:auto;vertical-align:-0.031em"> <em>first:</em> <img class="inline-scan" src="../scans/reflow-bands/p0330/b003-4.png" alt="Printed notation, page 305" width="682" height="90" style="width:8.800em;height:auto;vertical-align:-0.315em"> for some <img class="inline-scan" src="../scans/reflow-bands/p0330/b003-5.png" alt="Printed notation, page 305" width="214" height="70" style="width:2.761em;height:auto;vertical-align:-0.199em"> On the other hand, the integral *diverges* if there exist both a number <img class="inline-scan" src="../scans/p0330/i006.png" alt="Original inline notation, page 305" width="175" height="69" style="width:2.234em;height:auto;vertical-align:-0.115em"> and a fixed number <i>N</i>, such that everywhere in the interval <img class="inline-scan" src="../scans/p0330/i008.png" alt="Original inline notation, page 305" width="346" height="65" style="width:4.417em;height:auto;vertical-align:-0.128em"> the inequality <img class="inline-scan" src="../scans/reflow-inline/p0330/i009-1.png" alt="Original printed text, page 305" width="610" height="80" style="width:7.800em;height:auto;vertical-align:-0.294em"> is true; in other words, <i>if at the</i> <i>point</i> <img class="inline-scan" src="../scans/reflow-inline/p0330/i012-2.png" alt="Original printed text, page 305" width="193" height="79" style="width:2.468em;height:auto;vertical-align:-0.294em"> <i>the positive</i> <i>function</i> <i>f</i>(<i>x</i>) *becomes infinite of the first order at least.*

The proof follows almost immediately by comparison with the very simple special case just discussed. In order to prove the first part of the theorem we

[![Original typesetting on page 305, passage 4](../../scans/p0330/b004.png)](../../scans/p0330/b004.png)

and hence also

[![Original typesetting on page 305, passage 5](../../scans/p0330/b005.png)](../../scans/p0330/b005.png)

<img class="inline-scan" src="../scans/p0330/i014.png" alt="Original inline notation, page 305" width="296" height="58" style="width:3.779em;height:auto;vertical-align:-0.038em"> the integral on the right, which is obtained from the <img class="inline-scan" src="../scans/p0330/i015.png" alt="Original inline notation, page 305" width="490" height="82" style="width:6.255em;height:auto;vertical-align:-0.281em"> by a simple substitution of <img class="inline-scan" src="../scans/reflow-bands/p0330/b006-0.png" alt="Printed notation, page 305" width="426" height="70" style="width:5.438em;height:auto;vertical-align:-0.157em"> has a limit and therefore stays

<a id="page-331"></a>

## Page 306

[Original page](../../scans/p0331.png)

bounded. Moreover, the values of the integral in the middle increase monotonically as <img class="inline-scan" src="../../scans/p0331/i001.png" alt="Original inline notation, page 306" width="211" height="66" style="width:2.638em;height:auto;vertical-align:-0.150em"> since they are also bounded, they must possess a limit and the integral

[![Original typesetting, page 306](../scans/reflow-bands/p0331/b001-0.png)](../scans/reflow-bands/p0331/b001-0.png)

converges. The convergence of the integral of <img class="inline-scan" src="../scans/reflow-bands/p0331/b001-1.png" alt="Printed notation, page 306" width="378" height="76" style="width:4.725em;height:auto;vertical-align:-0.230em"> then also implies

[![Original typesetting, page 306](../scans/reflow-bands/p0331/b001-2.png)](../scans/reflow-bands/p0331/b001-2.png)

The proof of the second part of the theorem is left as an exercise for the reader.

We likewise see at once that exactly analogous theorems hold where the *lower* boundary of the integral is a point of infinite discontinuity. If a point of infinite discontinuity lies in the interior of the interval of integration, we merely separate the interval into two subintervals by this point and then apply these considerations to each of these.

As an example we consider the elliptic integral

[![Original typesetting on page 306, passage 3](../../scans/p0331/b003.png)](../../scans/p0331/b003.png)

integrand becomes infinite only of order <img class="inline-scan" src="../../scans/p0331/i002.png" alt="Original inline notation, page 306" width="55" height="77" style="width:0.688em;height:auto;vertical-align:-0.200em"> from which it follows that the improper integral converges. (For <img class="inline-scan" src="../../scans/p0331/i003.png" alt="Original inline notation, page 306" width="188" height="56" style="width:2.350em;height:auto;vertical-align:0.000em"> the integral diverges.)

<img class="inline-scan" src="../../scans/p0331/i004.png" alt="Original inline notation, page 306" width="57" height="42" style="width:0.720em;height:auto;vertical-align:-0.038em"> ***Infinite Interval of Integration***

Another important extension of the concept of integral concerns an infinite interval of integration. For a precise formulation, we introduce the following notation: If the integral

[![Original typesetting on page 306, passage 4](../../scans/p0331/b004.png)](../../scans/p0331/b004.png)

of <i>f</i>(<i>x</i>) over the infinite interval <img class="inline-scan" src="../scans/p0331/i007.png" alt="Original inline notation, page 306" width="304" height="64" style="width:3.800em;height:auto;vertical-align:-0.175em">

[![Original typesetting on page 306, passage 5](../../scans/p0331/b005.png)](../../scans/p0331/b005.png)

Again, such an integral is called *convergent.*

*Examples.* Simple examples of the various possibilities are again given by

[![Original typesetting on page 306, passage 6](../../scans/p0331/b006.png)](../../scans/p0331/b006.png)

<a id="page-332"></a>

## Page 307

[Original page](../../scans/p0332.png)

Here we see that, if we again exclude the case or. <img class="inline-scan" src="../scans/reflow-inline/p0332/i001-2.png" alt="Original inline notation, page 307" width="136" height="67" style="width:1.755em;height:auto;vertical-align:-0.168em"> the integral to infinity exists for the case <img class="inline-scan" src="../scans/reflow-bands/p0332/b001-0.png" alt="Printed notation, page 307" width="210" height="69" style="width:2.710em;height:auto;vertical-align:-0.185em"> and. in fact,

[![Original typesetting, page 307](../scans/reflow-bands/p0332/b001-1.png)](../scans/reflow-bands/p0332/b001-1.png)

when or. <img class="inline-scan" src="../scans/reflow-inline/p0332/i002-2.png" alt="Original inline notation, page 307" width="133" height="69" style="width:1.716em;height:auto;vertical-align:-0.142em"> the integral no longer exists. For the case or. <img class="inline-scan" src="../scans/reflow-inline/p0332/i003-2.png" alt="Original inline notation, page 307" width="110" height="55" style="width:1.419em;height:auto;vertical-align:-0.013em"> the integral again clearly fails to exist since <img class="inline-scan" src="../../scans/p0332/i004.png" alt="Original inline notation, page 307" width="160" height="79" style="width:2.065em;height:auto;vertical-align:-0.297em"> tends to infinity as <img class="inline-scan" src="../../scans/p0332/i005.png" alt="Original inline notation, page 307" width="41" height="36" style="width:0.529em;height:auto;vertical-align:0.026em"> does. We see therefore that with regard to integration over an infinite interval the functions <img class="inline-scan" src="../../scans/p0332/i006.png" alt="Original inline notation, page 307" width="123" height="72" style="width:1.587em;height:auto;vertical-align:-0.168em"> do not behave in the same way as for integration up to the origin. This statement also is made plausible by a glance at Fig. <img class="inline-scan" src="../../scans/p0332/i007.png" alt="Original inline notation, page 307" width="149" height="56" style="width:1.923em;height:auto;vertical-align:-0.039em"> For obviously, the larger or. is, the more closely do the curves draw towards the <img class="inline-scan" src="../scans/reflow-inline/p0332/i009-1.png" alt="Original inline notation, page 307" width="189" height="68" style="width:2.439em;height:auto;vertical-align:-0.168em"> for <img class="inline-scan" src="../scans/reflow-inline/p0332/i009-3.png" alt="Original inline notation, page 307" width="258" height="68" style="width:3.329em;height:auto;vertical-align:-0.168em"> thus it is plausible that the area under consideration tends to a definite limit for sufficiently large values of or..

The following criterion for the existence of an integral with an infinite limit is <img class="inline-scan" src="../scans/reflow-inline/p0332/i011-2.png" alt="Original printed text, page 307" width="184" height="66" style="width:2.374em;height:auto;vertical-align:-0.090em"> useful. (We again assume that for sufficiently large values of <i>x</i>, say for <img class="inline-scan" src="../scans/reflow-inline/p0332/i015-2.png" alt="Original inline notation, page 307" width="212" height="71" style="width:2.736em;height:auto;vertical-align:-0.168em"> the integrand is continuous.)

*Criterion of Convergence*

[![Original typesetting on page 307, passage 2](../../scans/p0332/b002.png)](../../scans/p0332/b002.png)

<img class="inline-scan" src="../scans/p0332/i016.png" alt="Original inline notation, page 307" width="38" height="39" style="width:0.490em;height:auto;vertical-align:0.000em"> *higher order than the first,* that is, if there is a number <img class="inline-scan" src="../scans/p0332/i017.png" alt="Original inline notation, page 307" width="178" height="60" style="width:2.297em;height:auto;vertical-align:-0.052em"> such that for all values of <img class="inline-scan" src="../scans/p0332/i018.png" alt="Original inline notation, page 307" width="59" height="50" style="width:0.761em;height:auto;vertical-align:-0.155em"> that are sufficiently large. the relation <img class="inline-scan" src="../scans/p0332/i019.png" alt="Original inline notation, page 307" width="457" height="80" style="width:5.897em;height:auto;vertical-align:-0.297em"> is true,

[![Original typesetting on page 307, passage 3](../../scans/p0332/b003.png)](../../scans/p0332/b003.png)

Again, *the integral diverges* <img class="inline-scan" src="../scans/p0332/i020.png" alt="Original inline notation, page 307" width="60" height="79" style="width:0.783em;height:auto;vertical-align:-0.300em"> *the function remains positive and vanishes at* *infinity to an order not higher than the first,* that is, if there is a fixed number <img class="inline-scan" src="../scans/reflow-bands/p0332/b004-0.png" alt="Printed notation, page 307" width="216" height="61" style="width:2.784em;height:auto;vertical-align:-0.083em"> such that <img class="inline-scan" src="../scans/reflow-bands/p0332/b004-1.png" alt="Printed notation, page 307" width="359" height="81" style="width:4.627em;height:auto;vertical-align:-0.315em">

The proof of these <img class="inline-scan" src="../scans/p0332/i021.png" alt="Original inline notation, page 307" width="233" height="63" style="width:3.006em;height:auto;vertical-align:-0.026em"> is exactly parallel to the previous argument and

[![Original typesetting on page 307, passage 5](../../scans/p0332/b005.png)](../../scans/p0332/b005.png)

vanishes at infinity to the second order. We see at once that the integral

[![Original typesetting on page 307, passage 6](../../scans/p0332/b006.png)](../../scans/p0332/b006.png)

Another equally simple example is

[![Original typesetting on page 307, passage 7](../../scans/p0332/b007.png)](../../scans/p0332/b007.png)

Then obviously also

[![Original typesetting on page 307, passage 8](../../scans/p0332/b008.png)](../../scans/p0332/b008.png)

<a id="page-333"></a>

## Page 308

[Original page](../../scans/p0333.png)

since the integrand is an even function. It is curious that the area between the curve and <img class="inline-scan" src="../../scans/p0333/i001.png" alt="Original inline notation, page 308" width="485" height="74" style="width:5.820em;height:auto;vertical-align:-0.156em"> and the <img class="inline-scan" src="../scans/p0333/i002.png" alt="Original inline notation, page 308" width="193" height="57" style="width:2.316em;height:auto;vertical-align:-0.012em"> (see Fig. <img class="inline-scan" src="../../scans/p0333/i003.png" alt="Original inline notation, page 308" width="361" height="79" style="width:4.332em;height:auto;vertical-align:-0.264em"> that extends to infinity turns out to be the same as that of a circle of radius one.

[![Original typesetting on page 308, passage 1](../../scans/p0333/b001.png)](../../scans/p0333/b001.png)

<i>f</i>. <i>The Gamma Function</i>

A further example of particular importance in analysis is that of the so-called gamma function

[![Original typesetting on page 308, passage 2](../../scans/p0333/b002.png)](../../scans/p0333/b002.png)

Splitting up the interval of integration into one part from <img class="inline-scan" src="../scans/reflow-inline/p0333/i005-1.png" alt="Original inline notation, page 308" width="207" height="61" style="width:2.484em;height:auto;vertical-align:-0.024em"> to <img class="inline-scan" src="../scans/reflow-inline/p0333/i006-1.png" alt="Original printed text, page 308" width="200" height="62" style="width:2.400em;height:auto;vertical-align:-0.012em"> and another one from <img class="inline-scan" src="../scans/reflow-inline/p0333/i007-2.png" alt="Original printed text, page 308" width="199" height="74" style="width:2.388em;height:auto;vertical-align:-0.144em"> to <img class="inline-scan" src="../scans/reflow-inline/p0333/i007-4.png" alt="Original printed text, page 308" width="269" height="74" style="width:3.228em;height:auto;vertical-align:-0.144em"> we see that the integral over the first part clearly converges, since <img class="inline-scan" src="../scans/reflow-bands/p0333/b003-0.png" alt="Printed notation, page 308" width="687" height="85" style="width:8.244em;height:auto;vertical-align:-0.221em"> with

[![Original typesetting, page 308](../scans/reflow-bands/p0333/b003-1.png)](../scans/reflow-bands/p0333/b003-1.png)

criterion of convergence is also satisfied; for example, for <img class="inline-scan" src="../scans/reflow-inline/p0333/i009-1.png" alt="Original inline notation, page 308" width="222" height="73" style="width:2.664em;height:auto;vertical-align:-0.144em"> we

[![Original typesetting on page 308, passage 4](../../scans/p0333/b004.png)](../../scans/p0333/b004.png)

gamma function which we consider as a function of the number <img class="inline-scan" src="../../scans/p0333/i010.png" alt="Original inline notation, page 308" width="40" height="41" style="width:0.480em;height:auto;vertical-align:-0.012em"> (not necessarily an integer) satisfies a remarkable relation obtained by integration by parts as follows. First, we have (with <img class="inline-scan" src="../scans/reflow-bands/p0333/b005-0.png" alt="Printed notation, page 308" width="446" height="81" style="width:5.352em;height:auto;vertical-align:-0.233em">

[![Original typesetting, page 308](../scans/reflow-bands/p0333/b005-1.png)](../scans/reflow-bands/p0333/b005-1.png)

If we take this integral relation between <img class="inline-scan" src="../scans/reflow-bands/p0333/b005-2.png" alt="Printed notation, page 308" width="272" height="65" style="width:3.264em;height:auto;vertical-align:-0.040em"> and then let <img class="inline-scan" src="../scans/reflow-bands/p0333/b005-3.png" alt="Printed notation, page 308" width="55" height="61" style="width:0.660em;height:auto;vertical-align:-0.016em"> increase beyond all bounds, we immediately obtain

[![Original typesetting on page 308, passage 6](../../scans/p0333/b006.png)](../../scans/p0333/b006.png)

and by this recurrence formula, provided <img class="inline-scan" src="../../scans/p0333/i011.png" alt="Original inline notation, page 308" width="50" height="58" style="width:0.600em;height:auto;vertical-align:-0.228em"> is an integer and <img class="inline-scan" src="../../scans/p0333/i012.png" alt="Original inline notation, page 308" width="405" height="79" style="width:4.860em;height:auto;vertical-align:-0.228em"> it follows that

[![Original typesetting on page 308, passage 7](../../scans/p0333/b007.png)](../../scans/p0333/b007.png)

we have

[![Original typesetting on page 308, passage 8](../../scans/p0333/b008.png)](../../scans/p0333/b008.png)

a most useful expression of a factorial by an integral.

<a id="page-334"></a>

## Page 309

[Original page](../../scans/p0334.png)

*Other Examples.* The integrals

[![Original typesetting on page 309, passage 1](../../scans/p0334/b001.png)](../../scans/p0334/b001.png)

also converge, as we may easily deduce from our criterion. The first one is identical with <img class="inline-scan" src="../../scans/p0334/i001.png" alt="Original inline notation, page 309" width="200" height="77" style="width:2.553em;height:auto;vertical-align:-0.191em"> the second one with <img class="inline-scan" src="../scans/reflow-inline/p0334/i002-1.png" alt="Original inline notation, page 309" width="438" height="80" style="width:5.591em;height:auto;vertical-align:-0.217em"> for <img class="inline-scan" src="../scans/reflow-inline/p0334/i002-3.png" alt="Original inline notation, page 309" width="286" height="80" style="width:3.651em;height:auto;vertical-align:-0.217em"> as is seen by the substitution <img class="inline-scan" src="../../scans/p0334/i003.png" alt="Original inline notation, page 309" width="835" height="86" style="width:10.660em;height:auto;vertical-align:-0.217em">

<i>g</i>. <b><i>The Dirichlet Integral</i></b>

In many applications we encounter integrals whose convergence does not follow directly from our criterion. An important example is furnished by the integral

[![Original typesetting on page 309, passage 2](../../scans/p0334/b002.png)](../../scans/p0334/b002.png)

investigated by Dirichlet. If the upper limit is not infinite but finite, the integral is convergent since the function <img class="inline-scan" src="../../scans/p0334/i005.png" alt="Original inline notation, page 309" width="263" height="73" style="width:3.357em;height:auto;vertical-align:-0.191em"> is continuous for all finite <img class="inline-scan" src="../../scans/p0334/i006.png" alt="Original inline notation, page 309" width="66" height="52" style="width:0.843em;height:auto;vertical-align:-0.191em">

[![Original typesetting, page 309](../scans/reflow-bands/p0334/b003-0.png)](../scans/reflow-bands/p0334/b003-0.png)

integral <img class="inline-scan" src="../scans/reflow-bands/p0334/b003-1.png" alt="Printed notation, page 309" width="39" height="58" style="width:0.498em;height:auto;vertical-align:-0.056em"> is due to the periodic change in sign of the integrand, which causes contributions to the integral from neighboring intervals of length <img class="inline-scan" src="../../scans/p0334/i007.png" alt="Original inline notation, page 309" width="41" height="30" style="width:0.523em;height:auto;vertical-align:0.000em"> almost to cancel one another (Fig. 3.32). Thus the sum of the infinitely many areas

[![Figure 3.32](../scans/reflow-figures/0334-004-01.png)](../scans/reflow-figures/0334-004-01.png)

**Figure 3.32** Graph of *y* = (sin *x*)/*x*.

<a id="page-335"></a>

## Page 310

[Original page](../../scans/p0335.png)

[![Original typesetting, page 310](../scans/reflow-bands/p0335/b001-0.png)](../scans/reflow-bands/p0335/b001-0.png)

the <img class="inline-scan" src="../scans/reflow-bands/p0335/b001-1.png" alt="Printed notation, page 310" width="192" height="59" style="width:2.400em;height:auto;vertical-align:-0.055em"> as positive and below the <img class="inline-scan" src="../scans/reflow-bands/p0335/b001-2.png" alt="Printed notation, page 310" width="191" height="59" style="width:2.388em;height:auto;vertical-align:-0.055em"> as negative. (On the other hand. the sum of the numerical values of all areas, that is, the integral,

[![Original typesetting on page 310, passage 2](../../scans/p0335/b002.png)](../../scans/p0335/b002.png)

can easily be shown to diverge.)

The alternating character of the function <img class="inline-scan" src="../../scans/p0335/i001.png" alt="Original inline notation, page 310" width="150" height="58" style="width:1.875em;height:auto;vertical-align:-0.025em"> accounts for the fact that

[![Original typesetting on page 310, passage 3](../../scans/p0335/b003.png)](../../scans/p0335/b003.png)

is bounded for all <img class="inline-scan" src="../../scans/p0335/i002.png" alt="Original inline notation, page 310" width="58" height="40" style="width:0.725em;height:auto;vertical-align:-0.038em"> We make use of this fact in estimating the expression

[![Original typesetting on page 310, passage 4](../../scans/p0335/b004.png)](../../scans/p0335/b004.png)

Integration by parts shows that

[![Original typesetting, page 310](../scans/reflow-bands/p0335/b005-0.png)](../scans/reflow-bands/p0335/b005-0.png)

Hence

[![Original typesetting, page 310](../scans/reflow-bands/p0335/b005-1.png)](../scans/reflow-bands/p0335/b005-1.png)

where the integral on the right-hand side clearly is convergent. In other words, the integral <img class="inline-scan" src="../../scans/p0335/i003.png" alt="Original inline notation, page 310" width="36" height="54" style="width:0.450em;height:auto;vertical-align:-0.025em"> exists. In Section <img class="inline-scan" src="../../scans/p0335/i004.png" alt="Original inline notation, page 310" width="127" height="57" style="width:1.588em;height:auto;vertical-align:-0.038em"> we shall establish further the remarkable fact that <i>I</i> has the value <img class="inline-scan" src="../scans/reflow-inline/p0335/i007-2.png" alt="Original printed text, page 310" width="118" height="72" style="width:1.475em;height:auto;vertical-align:-0.188em">

<i>h</i>. <i>Substitution.</i> <i>Fresnel Integrals</i>

Obviously, all rules for the substitution of new variables, etc., remain valid for convergent improper integrals. Often such trans- formations can lead to different, more tractable expressions for the integral.

As an example, to calculate

[![Original typesetting on page 310, passage 7](../../scans/p0335/b007.png)](../../scans/p0335/b007.png)

<a id="page-336"></a>

## Page 311

[Original page](../../scans/p0336.png)

Another example in the investigation of improper integrals is given by the *Fresnel integrals,* which occur in the theory of diffraction of light:

[![Original typesetting, page 311](../scans/reflow-bands/p0336/b001-0.png)](../scans/reflow-bands/p0336/b001-0.png)

The substitution <img class="inline-scan" src="../scans/reflow-inline/p0336/i001-2.png" alt="Original printed text, page 311" width="236" height="86" style="width:2.832em;height:auto;vertical-align:-0.276em"> yields

[![Original typesetting on page 311, passage 2](../../scans/p0336/b002.png)](../../scans/p0336/b002.png)

Integrating by parts, we find

[![Original typesetting on page 311, passage 3](../../scans/p0336/b003.png)](../../scans/p0336/b003.png)

As <i>A</i> and <i>B</i> tend to zero and infinity respectively, we see by the same argument as for the Dirichlet integral that the integral <img class="inline-scan" src="../scans/reflow-inline/p0336/i003-1.png" alt="Original inline notation, page 311" width="78" height="81" style="width:0.936em;height:auto;vertical-align:-0.276em"> converges. The convergence of the integral <img class="inline-scan" src="../../scans/p0336/i004.png" alt="Original inline notation, page 311" width="76" height="75" style="width:0.912em;height:auto;vertical-align:-0.204em"> is proved in exactly the same way.

These Fresnel integrals show that an improper integral may exist even if the integrand does not tend to zero as <img class="inline-scan" src="../../scans/p0336/i005.png" alt="Original inline notation, page 311" width="266" height="44" style="width:3.192em;height:auto;vertical-align:0.000em"> In fact, an improper integral can exist even when the integrand is unbounded, as is shown by the example

[![Original typesetting on page 311, passage 4](../../scans/p0336/b004.png)](../../scans/p0336/b004.png)

When <img class="inline-scan" src="../scans/reflow-inline/p0336/i006-2.png" alt="Original inline notation, page 311" width="304" height="74" style="width:3.648em;height:auto;vertical-align:-0.156em"> that is, when <img class="inline-scan" src="../scans/p0336/i007.png" alt="Original inline notation, page 311" width="926" height="99" style="width:11.112em;height:auto;vertical-align:-0.168em"> the integrand becomes <img class="inline-scan" src="../scans/reflow-bands/p0336/b005-0.png" alt="Printed notation, page 311" width="902" height="100" style="width:10.824em;height:auto;vertical-align:-0.197em"> so that the integrand is unbounded. By the substitution <img class="inline-scan" src="../scans/reflow-bands/p0336/b005-1.png" alt="Printed notation, page 311" width="255" height="77" style="width:3.060em;height:auto;vertical-align:-0.173em"> however, the integral is reduced to

[![Original typesetting, page 311](../scans/reflow-bands/p0336/b005-2.png)](../scans/reflow-bands/p0336/b005-2.png)

which we have just shown to be convergent.

By means of a substitution an improper integral may often be transformed into a proper one. For example, the transformation

[![Original typesetting on page 311, passage 6](../../scans/p0336/b006.png)](../../scans/p0336/b006.png)

On the other hand, integrals of continuous <img class="inline-scan" src="../scans/reflow-inline/p0336/i011-1.png" alt="Original printed text, page 311" width="340" height="82" style="width:4.080em;height:auto;vertical-align:-0.240em"> may be trans- formed into improper integrals; this occurs if the transformation <img class="inline-scan" src="../scans/reflow-inline/p0336/i013-1.png" alt="Original printed text, page 311" width="310" height="83" style="width:3.720em;height:auto;vertical-align:-0.228em"> is such that at the end of the interval of integration the derivative <img class="inline-scan" src="../scans/reflow-inline/p0336/i017-2.png" alt="Original inline notation, page 311" width="164" height="84" style="width:1.968em;height:auto;vertical-align:-0.228em"> vanishes, so that <img class="inline-scan" src="../../scans/p0336/i018.png" alt="Original inline notation, page 311" width="191" height="82" style="width:2.292em;height:auto;vertical-align:-0.204em"> is infinite.

<a id="page-337"></a>

## Page 312

[Original page](../../scans/p0337.png)

### 3.16 The Differential Equations of the Trigonometric Functions {#chapter-03-s22}

<img class="inline-scan" src="../../scans/p0337/i001.png" alt="Original inline notation, page 312" width="62" height="64" style="width:0.759em;height:auto;vertical-align:-0.049em"> *Introductory Remarks on Differential Equations*

[![Original typesetting on page 312, passage 1](../../scans/p0337/b001.png)](../../scans/p0337/b001.png)

Integration is merely the first step into a much more extensive field: Instead of inverting differentiation by integration, that is of solving the equation <img class="inline-scan" src="../../scans/p0337/i002.png" alt="Original inline notation, page 312" width="325" height="81" style="width:3.786em;height:auto;vertical-align:-0.198em"> with given <i>f</i>(<i>x</i>) for <img class="inline-scan" src="../scans/reflow-inline/p0337/i003-3.png" alt="Original inline notation, page 312" width="337" height="80" style="width:3.926em;height:auto;vertical-align:-0.198em"> we might aim at finding functions <img class="inline-scan" src="../../scans/p0337/i004.png" alt="Original inline notation, page 312" width="313" height="79" style="width:3.647em;height:auto;vertical-align:-0.198em"> which satisfy more general relationships between <img class="inline-scan" src="../../scans/p0337/i005.png" alt="Original inline notation, page 312" width="40" height="56" style="width:0.466em;height:auto;vertical-align:-0.175em"> and derivatives of <img class="inline-scan" src="../../scans/p0337/i006.png" alt="Original inline notation, page 312" width="60" height="56" style="width:0.699em;height:auto;vertical-align:-0.175em"> Such "differential equations" occur everywhere in applications as well as in strictly theoretical contexts. Penetrating studies far beyond the framework of this book are made of these equations: we shall return to some elementary

[![Original typesetting on page 312, passage 2](../../scans/p0337/b002.png)](../../scans/p0337/b002.png)

aspects of the theory of differential equations later in this and the following volume. At this stage we confine ourselves to a quite simple, yet significant, example. We shall discuss the differential equations of the functions <img class="inline-scan" src="../scans/reflow-inline/p0337/i007-1.png" alt="Original inline notation, page 312" width="161" height="73" style="width:1.876em;height:auto;vertical-align:-0.151em"> and <img class="inline-scan" src="../scans/reflow-inline/p0337/i007-3.png" alt="Original inline notation, page 312" width="197" height="73" style="width:2.295em;height:auto;vertical-align:-0.151em"> which we have already mentioned on

[![Original typesetting on page 312, passage 3](../../scans/p0337/b003.png)](../../scans/p0337/b003.png)

Although in elementary trigonometry these functions and their properties were taken from a geometric standpoint, we now discard the reliance on geometric intuition and put the trigonometric functions in a simple way on a precise, analytical basis, in accordance with the general trend of development mentioned before.

<img class="inline-scan" src="../scans/reflow-inline/p0337/i012-1.png" alt="Original inline notation, page 312" width="280" height="62" style="width:3.428em;height:auto;vertical-align:-0.037em"> <i>and</i> <img class="inline-scan" src="../scans/reflow-inline/p0337/i012-3.png" alt="Original inline notation, page 312" width="177" height="62" style="width:2.167em;height:auto;vertical-align:-0.037em"> *Defined by* <img class="inline-scan" src="../../scans/p0337/i013.png" alt="Original inline notation, page 312" width="40" height="41" style="width:0.490em;height:auto;vertical-align:-0.024em"> *Differential Equation*

*and Initial Conditions*

We consider the differential equation

[![Original typesetting on page 312, passage 4](../../scans/p0337/b004.png)](../../scans/p0337/b004.png)

with the aim of characterizing solutions <img class="inline-scan" src="../../scans/p0337/i014.png" alt="Original inline notation, page 312" width="135" height="78" style="width:1.573em;height:auto;vertical-align:-0.198em"> which we shall identify with the sine and cosine functions. Any function <img class="inline-scan" src="../scans/reflow-inline/p0337/i015-1.png" alt="Original inline notation, page 312" width="312" height="84" style="width:3.635em;height:auto;vertical-align:-0.245em"> satisfying the equation, that is for which <img class="inline-scan" src="../scans/reflow-bands/p0337/b005-0.png" alt="Printed notation, page 312" width="639" height="83" style="width:7.445em;height:auto;vertical-align:-0.238em"> is called a <img class="inline-scan" src="../scans/reflow-bands/p0337/b005-1.png" alt="Printed notation, page 312" width="317" height="67" style="width:3.693em;height:auto;vertical-align:-0.039em">

At once we realize that together with a solution <img class="inline-scan" src="../scans/reflow-inline/p0337/i016-1.png" alt="Original inline notation, page 312" width="312" height="78" style="width:3.635em;height:auto;vertical-align:-0.186em"> the function <img class="inline-scan" src="../scans/reflow-bands/p0337/b006-0.png" alt="Printed notation, page 312" width="479" height="81" style="width:5.581em;height:auto;vertical-align:-0.214em"> for arbitrary constant <img class="inline-scan" src="../scans/reflow-bands/p0337/b006-1.png" alt="Printed notation, page 312" width="40" height="65" style="width:0.466em;height:auto;vertical-align:-0.028em"> is also a solution, as immediately verified by differentiating <img class="inline-scan" src="../scans/reflow-bands/p0337/b006-2.png" alt="Printed notation, page 312" width="313" height="79" style="width:3.647em;height:auto;vertical-align:-0.203em"> twice with respect to <img class="inline-scan" src="../scans/reflow-bands/p0337/b006-3.png" alt="Printed notation, page 312" width="61" height="46" style="width:0.711em;height:auto;vertical-align:-0.016em"> Similarly, it is immediately seen that with <img class="inline-scan" src="../../scans/p0337/i017.png" alt="Original inline notation, page 312" width="145" height="77" style="width:1.689em;height:auto;vertical-align:-0.186em"> the derivative <img class="inline-scan" src="../../scans/p0337/i018.png" alt="Original inline notation, page 312" width="340" height="81" style="width:3.961em;height:auto;vertical-align:-0.175em"> is also a solution, as is of course, <img class="inline-scan" src="../../scans/p0337/i019.png" alt="Original inline notation, page 312" width="181" height="77" style="width:2.109em;height:auto;vertical-align:-0.198em"> with a constant factor <img class="inline-scan" src="../scans/p0337/i020.png" alt="Original inline notation, page 312" width="192" height="61" style="width:2.237em;height:auto;vertical-align:-0.012em"> addition, together with <img class="inline-scan" src="../scans/reflow-inline/p0337/i021-1.png" alt="Original inline notation, page 312" width="171" height="78" style="width:1.992em;height:auto;vertical-align:-0.175em"> and <img class="inline-scan" src="../scans/reflow-inline/p0337/i021-3.png" alt="Original inline notation, page 312" width="169" height="78" style="width:1.969em;height:auto;vertical-align:-0.175em"> any linear combination <img class="inline-scan" src="../../scans/p0337/i022.png" alt="Original inline notation, page 312" width="328" height="78" style="width:3.821em;height:auto;vertical-align:-0.151em"> <img class="inline-scan" src="../../scans/p0337/i023.png" alt="Original inline notation, page 312" width="509" height="78" style="width:5.930em;height:auto;vertical-align:-0.198em"> with constants <img class="inline-scan" src="../scans/reflow-inline/p0337/i024-1.png" alt="Original inline notation, page 312" width="60" height="78" style="width:0.699em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0337/i024-3.png" alt="Original inline notation, page 312" width="62" height="78" style="width:0.722em;height:auto;vertical-align:-0.198em"> is a solution.

[![Original typesetting on page 312, passage 7](../../scans/p0337/b007.png)](../../scans/p0337/b007.png)

<img class="inline-scan" src="../../scans/p0337/i025.png" alt="Original inline notation, page 312" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.251em"> Of course, it is always understood that the functions under consideration are sufficiently differentiable.

<a id="page-338"></a>

## Page 313

[Original page](../../scans/p0338.png)

To single out from the multitude of solutions of the differential equation a specific one, we impose "initial conditions" stipulating that for <img class="inline-scan" src="../scans/reflow-inline/p0338/i001-2.png" alt="Original inline notation, page 313" width="209" height="64" style="width:2.508em;height:auto;vertical-align:-0.012em"> the values of <img class="inline-scan" src="../scans/reflow-inline/p0338/i002-1.png" alt="Original inline notation, page 313" width="311" height="82" style="width:3.732em;height:auto;vertical-align:-0.216em"> and <img class="inline-scan" src="../scans/reflow-inline/p0338/i002-3.png" alt="Original inline notation, page 313" width="362" height="82" style="width:4.344em;height:auto;vertical-align:-0.216em"> be prescribed as <i>a</i> and <i>b</i> respectively. We state first:

*The- solution is uniquely determined by these initial values.* For the proof we start with a general remark valid for any solution <img class="inline-scan" src="../../scans/p0338/i004.png" alt="Original inline notation, page 313" width="60" height="44" style="width:0.720em;height:auto;vertical-align:-0.048em"> By multiplying the differential equation with <img class="inline-scan" src="../../scans/p0338/i005.png" alt="Original inline notation, page 313" width="104" height="65" style="width:1.248em;height:auto;vertical-align:-0.024em"> we find because of <img class="inline-scan" src="../scans/reflow-bands/p0338/b001-0.png" alt="Printed notation, page 313" width="1077" height="86" style="width:12.924em;height:auto;vertical-align:-0.245em"> the equation

[![Original typesetting, page 313](../scans/reflow-bands/p0338/b001-1.png)](../scans/reflow-bands/p0338/b001-1.png)

which can be integrated at once and implies

[![Original typesetting on page 313, passage 2](../../scans/p0338/b002.png)](../../scans/p0338/b002.png)

where <i>c</i> is a constant, that is, does not depend on <i>x</i>; therefore <i>c</i> must have the same value as the left-hand side for <img class="inline-scan" src="../../scans/p0338/i008.png" alt="Original inline notation, page 313" width="225" height="62" style="width:2.700em;height:auto;vertical-align:-0.024em"> Thus we have for any solution <img class="inline-scan" src="../scans/reflow-bands/p0338/b003-0.png" alt="Printed notation, page 313" width="42" height="43" style="width:0.504em;height:auto;vertical-align:-0.029em">

[![Original typesetting, page 313](../scans/reflow-bands/p0338/b003-1.png)](../scans/reflow-bands/p0338/b003-1.png)

Now, suppose we have two solutions <img class="inline-scan" src="../scans/reflow-inline/p0338/i009-1.png" alt="Original inline notation, page 313" width="67" height="77" style="width:0.804em;height:auto;vertical-align:-0.216em"> and <img class="inline-scan" src="../scans/reflow-inline/p0338/i009-3.png" alt="Original inline notation, page 313" width="68" height="77" style="width:0.816em;height:auto;vertical-align:-0.216em"> with the same initial

[![Original typesetting, page 313](../scans/reflow-bands/p0338/b004-0.png)](../scans/reflow-bands/p0338/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0338/b004-1.png" alt="Printed notation, page 313" width="318" height="80" style="width:3.816em;height:auto;vertical-align:-0.221em"> Hence we have <img class="inline-scan" src="../scans/reflow-bands/p0338/b004-2.png" alt="Printed notation, page 313" width="203" height="63" style="width:2.436em;height:auto;vertical-align:-0.053em"> and for all <img class="inline-scan" src="../scans/reflow-bands/p0338/b004-3.png" alt="Printed notation, page 313" width="534" height="80" style="width:6.408em;height:auto;vertical-align:-0.197em"> this means that <img class="inline-scan" src="../scans/reflow-inline/p0338/i010-2.png" alt="Original inline notation, page 313" width="198" height="65" style="width:2.376em;height:auto;vertical-align:-0.024em"> and <img class="inline-scan" src="../scans/reflow-inline/p0338/i010-4.png" alt="Original inline notation, page 313" width="223" height="65" style="width:2.676em;height:auto;vertical-align:-0.024em"> which obviously proves our statement.

We now define the functions <img class="inline-scan" src="../scans/reflow-inline/p0338/i011-1.png" alt="Original inline notation, page 313" width="162" height="63" style="width:1.944em;height:auto;vertical-align:-0.024em"> and <img class="inline-scan" src="../scans/reflow-inline/p0338/i011-3.png" alt="Original inline notation, page 313" width="177" height="63" style="width:2.124em;height:auto;vertical-align:-0.024em"> as those solutions of the differential equation <img class="inline-scan" src="../../scans/p0338/i012.png" alt="Original inline notation, page 313" width="597" height="82" style="width:7.164em;height:auto;vertical-align:-0.204em"> for which the initial conditions are, respectively, for <img class="inline-scan" src="../scans/reflow-bands/p0338/b005-0.png" alt="Printed notation, page 313" width="349" height="77" style="width:4.188em;height:auto;vertical-align:-0.185em">

[![Original typesetting, page 313](../scans/reflow-bands/p0338/b005-1.png)](../scans/reflow-bands/p0338/b005-1.png)

We take for granted <img class="inline-scan" src="../scans/p0338/i013.png" alt="Original inline notation, page 313" width="156" height="75" style="width:1.872em;height:auto;vertical-align:-0.180em"> the fact that such solutions exist and are arbitrarily often differentiable, since its proof will be given later anyway in a more general context (see Section <img class="inline-scan" src="../../scans/p0338/i014.png" alt="Original inline notation, page 313" width="179" height="77" style="width:2.148em;height:auto;vertical-align:-0.192em">

The only solution <img class="inline-scan" src="../scans/reflow-bands/p0338/b006-0.png" alt="Printed notation, page 313" width="564" height="74" style="width:6.768em;height:auto;vertical-align:-0.125em"> for which <img class="inline-scan" src="../scans/reflow-bands/p0338/b006-1.png" alt="Printed notation, page 313" width="838" height="79" style="width:10.056em;height:auto;vertical-align:-0.173em"> is then the function <img class="inline-scan" src="../scans/reflow-bands/p0338/b006-2.png" alt="Printed notation, page 313" width="776" height="73" style="width:9.312em;height:auto;vertical-align:-0.125em"> This proves that every solution of the differential equation is a linear combination of <img class="inline-scan" src="../../scans/p0338/i015.png" alt="Original inline notation, page 313" width="180" height="44" style="width:2.160em;height:auto;vertical-align:0.000em">

[![Original typesetting on page 313, passage 7](../../scans/p0338/b007.png)](../../scans/p0338/b007.png)

Now we obtain the basic properties of the trigonometric functions from our differential equation <img class="inline-scan" src="../scans/reflow-bands/p0338/b008-0.png" alt="Printed notation, page 313" width="409" height="74" style="width:4.908em;height:auto;vertical-align:-0.113em"> applied, for example, to the

[![Original typesetting, page 313](../scans/reflow-bands/p0338/b008-1.png)](../scans/reflow-bands/p0338/b008-1.png)

integrations.

<a id="page-339"></a>

## Page 314

[Original page](../../scans/p0339.png)

function <img class="inline-scan" src="../scans/reflow-bands/p0339/b001-0.png" alt="Printed notation, page 314" width="349" height="65" style="width:4.106em;height:auto;vertical-align:-0.017em"> Obviously, with <img class="inline-scan" src="../scans/reflow-bands/p0339/b001-1.png" alt="Printed notation, page 314" width="43" height="43" style="width:0.506em;height:auto;vertical-align:-0.017em"> also <img class="inline-scan" src="../scans/reflow-bands/p0339/b001-2.png" alt="Printed notation, page 314" width="226" height="67" style="width:2.659em;height:auto;vertical-align:-0.040em"> is a solution:

[![Original typesetting, page 314](../scans/reflow-bands/p0339/b001-3.png)](../scans/reflow-bands/p0339/b001-3.png)

The central theorem of trigonometry is the addition theorem

[![Original typesetting on page 314, passage 2](../../scans/p0339/b002.png)](../../scans/p0339/b002.png)

It now follows immediately from our approach: First, the function <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-0.png" alt="Printed notation, page 314" width="399" height="80" style="width:4.694em;height:auto;vertical-align:-0.193em"> as a function of <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-1.png" alt="Printed notation, page 314" width="63" height="57" style="width:0.741em;height:auto;vertical-align:-0.169em"> with <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-2.png" alt="Printed notation, page 314" width="44" height="58" style="width:0.518em;height:auto;vertical-align:-0.181em"> remaining constant for the moment, is a solution <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-3.png" alt="Printed notation, page 314" width="136" height="81" style="width:1.600em;height:auto;vertical-align:-0.217em"> of the differential equation <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-4.png" alt="Printed notation, page 314" width="409" height="74" style="width:4.812em;height:auto;vertical-align:-0.146em"> satisfying for <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-5.png" alt="Printed notation, page 314" width="210" height="62" style="width:2.471em;height:auto;vertical-align:-0.017em"> the initial conditions <img class="inline-scan" src="../scans/reflow-bands/p0339/b003-6.png" alt="Printed notation, page 314" width="1037" height="84" style="width:12.200em;height:auto;vertical-align:-0.240em"> <img class="inline-scan" src="../../scans/p0339/i001.png" alt="Original inline notation, page 314" width="421" height="77" style="width:4.953em;height:auto;vertical-align:-0.176em"> Now, as verified immediately the solution-according to the preceding statement, the only one-for which <img class="inline-scan" src="../scans/reflow-inline/p0339/i002-1.png" alt="Original inline notation, page 314" width="305" height="79" style="width:3.588em;height:auto;vertical-align:-0.212em"> and

[![Original typesetting, page 314](../scans/reflow-bands/p0339/b004-0.png)](../scans/reflow-bands/p0339/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0339/b004-1.png" alt="Printed notation, page 314" width="398" height="80" style="width:4.682em;height:auto;vertical-align:-0.204em"> the expression

[![Original typesetting, page 314](../scans/reflow-bands/p0339/b004-2.png)](../scans/reflow-bands/p0339/b004-2.png)

as we wanted to prove.

The remarks in this section should suffice to indicate how trigonometric functions can be introduced in an entirely analytical manner without any reference to geometry.

Without going into further details we mention the following. The number <img class="inline-scan" src="../../scans/p0339/i003.png" alt="Original inline notation, page 314" width="87" height="77" style="width:1.024em;height:auto;vertical-align:-0.188em"> could now be defined as the smallest positive value of <i>x</i> for which <img class="inline-scan" src="../scans/reflow-inline/p0339/i004-4.png" alt="Original printed text, page 314" width="362" height="63" style="width:4.259em;height:auto;vertical-align:-0.035em">

The periodicity of the trigonometric functions likewise follows easily from the analytic approach.

We shall return to the analytical construction of the trigonometric functions by infinite power series (see Section <img class="inline-scan" src="../scans/p0339/i005.png" alt="Original inline notation, page 314" width="190" height="78" style="width:2.235em;height:auto;vertical-align:-0.224em">

### Problems {#chapter-03-s23}

[![Original typesetting on page 314, passage 6](../../scans/p0339/b006.png)](../../scans/p0339/b006.png)

<img class="inline-scan" src="../scans/reflow-inline/p0339/i006-1.png" alt="Original inline notation, page 314" width="120" height="71" style="width:1.412em;height:auto;vertical-align:-0.153em"> Calculate <i>F</i>(<i>x</i>) from the equation

[![Original typesetting on page 314, passage 7](../../scans/p0339/b007.png)](../../scans/p0339/b007.png)

<a id="page-340"></a>

## Page 315

[Original page](../../scans/p0340.png)

<img class="inline-scan" src="../../scans/p0340/i001.png" alt="Original inline notation, page 315" width="57" height="56" style="width:0.742em;height:auto;vertical-align:-0.026em"> Find the limit as <img class="inline-scan" src="../../scans/p0340/i002.png" alt="Original inline notation, page 315" width="199" height="41" style="width:2.590em;height:auto;vertical-align:-0.026em"> of the absolute value of the <img class="inline-scan" src="../../scans/p0340/i003.png" alt="Original inline notation, page 315" width="105" height="57" style="width:1.367em;height:auto;vertical-align:-0.026em"> derivative of <img class="inline-scan" src="../scans/reflow-inline/p0340/i004-1.png" alt="Original printed text, page 315" width="95" height="82" style="width:1.239em;height:auto;vertical-align:-0.287em"> at the point <img class="inline-scan" src="../scans/reflow-inline/p0340/i004-3.png" alt="Original printed text, page 315" width="211" height="82" style="width:2.752em;height:auto;vertical-align:-0.287em"> <b>3.</b> Prove if <i>f</i><sup>(<i>n</i>)</sup>(<i>x</i>) = 0 for all <img class="inline-scan" src="../scans/reflow-inline/p0340/i006-2.png" alt="Original printed text, page 315" width="355" height="80" style="width:4.630em;height:auto;vertical-align:-0.313em"> a polynomial of degree at most

[![Original typesetting on page 315, passage 1](../../scans/p0340/b001.png)](../../scans/p0340/b001.png)

<img class="inline-scan" src="../../scans/p0340/i008.png" alt="Original inline notation, page 315" width="58" height="55" style="width:0.757em;height:auto;vertical-align:-0.052em"> Determine the form of a rational function <img class="inline-scan" src="../../scans/p0340/i009.png" alt="Original inline notation, page 315" width="30" height="37" style="width:0.391em;height:auto;vertical-align:-0.013em"> for which

[![Original typesetting, page 315](../scans/reflow-bands/p0340/b002-0.png)](../scans/reflow-bands/p0340/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0340/b002-1.png" alt="Printed notation, page 315" width="59" height="57" style="width:0.770em;height:auto;vertical-align:-0.043em"> Prove by induction that the <img class="inline-scan" src="../scans/reflow-bands/p0340/b002-2.png" alt="Printed notation, page 315" width="106" height="60" style="width:1.383em;height:auto;vertical-align:-0.043em"> derivative of a product may be found according to the following rule (Leibnitz's rule):

[![Original typesetting, page 315](../scans/reflow-bands/p0340/b003-0.png)](../scans/reflow-bands/p0340/b003-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0340/b003-1.png" alt="Printed notation, page 315" width="1079" height="71" style="width:14.074em;height:auto;vertical-align:-0.200em"> Show that <img class="inline-scan" src="../scans/reflow-bands/p0340/b003-2.png" alt="Printed notation, page 315" width="71" height="71" style="width:0.926em;height:auto;vertical-align:-0.187em"> can be expressed as a linear combination of <img class="inline-scan" src="../scans/reflow-bands/p0340/b003-3.png" alt="Printed notation, page 315" width="289" height="70" style="width:3.765em;height:auto;vertical-align:-0.188em"> that is,

[![Original typesetting, page 315](../scans/reflow-bands/p0340/b003-4.png)](../scans/reflow-bands/p0340/b003-4.png)

where <i>p</i> and <i>q</i> are constants. Express all higher derivatives as linear combinations of <img class="inline-scan" src="../scans/reflow-inline/p0340/i011-2.png" alt="Original printed text, page 315" width="60" height="68" style="width:0.768em;height:auto;vertical-align:-0.166em"> and <i>y</i>.

[![Original typesetting on page 315, passage 4](../../scans/p0340/b004.png)](../../scans/p0340/b004.png)

<img class="inline-scan" src="../../scans/p0340/i012.png" alt="Original inline notation, page 315" width="54" height="55" style="width:0.704em;height:auto;vertical-align:-0.039em"> Find the second derivative of <img class="inline-scan" src="../../scans/p0340/i013.png" alt="Original inline notation, page 315" width="350" height="85" style="width:4.565em;height:auto;vertical-align:-0.313em"> 2. Differentiate the following function: <img class="inline-scan" src="../scans/reflow-inline/p0340/i016-2.png" alt="Original printed text, page 315" width="542" height="79" style="width:7.069em;height:auto;vertical-align:-0.287em"> is, the logarithm of <img class="inline-scan" src="../scans/reflow-bands/p0340/b005-0.png" alt="Printed notation, page 315" width="126" height="72" style="width:1.635em;height:auto;vertical-align:-0.187em"> to the base <img class="inline-scan" src="../scans/reflow-bands/p0340/b005-1.png" alt="Printed notation, page 315" width="515" height="72" style="width:6.681em;height:auto;vertical-align:-0.174em">

<img class="inline-scan" src="../../scans/p0340/i018.png" alt="Original inline notation, page 315" width="57" height="55" style="width:0.743em;height:auto;vertical-align:-0.039em"> What conditions must the coefficients <img class="inline-scan" src="../../scans/p0340/i019.png" alt="Original inline notation, page 315" width="379" height="69" style="width:4.943em;height:auto;vertical-align:-0.170em"> satisfy in order that

[![Original typesetting on page 315, passage 6](../../scans/p0340/b006.png)](../../scans/p0340/b006.png)

shall everywhere have a finite derivative that is never zero?

<img class="inline-scan" src="../scans/reflow-bands/p0340/b007-0.png" alt="Printed notation, page 315" width="61" height="58" style="width:0.796em;height:auto;vertical-align:-0.058em"> Show that <img class="inline-scan" src="../scans/reflow-bands/p0340/b007-1.png" alt="Printed notation, page 315" width="828" height="84" style="width:10.800em;height:auto;vertical-align:-0.214em"> where <img class="inline-scan" src="../scans/reflow-bands/p0340/b007-2.png" alt="Printed notation, page 315" width="158" height="73" style="width:2.061em;height:auto;vertical-align:-0.201em"> is a polynomial of degree <i>n</i>. Establish the recurrence relation

[![Original typesetting on page 315, passage 8](../../scans/p0340/b008.png)](../../scans/p0340/b008.png)

<img class="inline-scan" src="../../scans/p0340/i021.png" alt="Original inline notation, page 315" width="92" height="57" style="width:1.200em;height:auto;vertical-align:0.013em"> By applying Leibnitz's rule to

[![Original typesetting on page 315, passage 9](../../scans/p0340/b009.png)](../../scans/p0340/b009.png)

<a id="page-341"></a>

## Page 316

[Original page](../../scans/p0341.png)

obtain the recurrence relation

[![Original typesetting on page 316, passage 1](../../scans/p0341/b001.png)](../../scans/p0341/b001.png)

<img class="inline-scan" src="../../scans/p0341/i001.png" alt="Original inline notation, page 316" width="91" height="57" style="width:1.174em;height:auto;vertical-align:0.000em"> By combining the recurrence relations of Problems 4 and 5, obtain the differential equation

[![Original typesetting, page 316](../scans/reflow-bands/p0341/b002-0.png)](../scans/reflow-bands/p0341/b002-0.png)

satisfied by <img class="inline-scan" src="../scans/reflow-bands/p0341/b002-1.png" alt="Printed notation, page 316" width="178" height="72" style="width:2.297em;height:auto;vertical-align:-0.185em">

<img class="inline-scan" src="../../scans/p0341/i003.png" alt="Original inline notation, page 316" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.013em"> Find the polynomial solution

[![Original typesetting on page 316, passage 3](../../scans/p0341/b003.png)](../../scans/p0341/b003.png)

<img class="inline-scan" src="../../scans/p0341/i004.png" alt="Original inline notation, page 316" width="58" height="55" style="width:0.748em;height:auto;vertical-align:-0.013em"> Find the polynomial solution

[![Original typesetting on page 316, passage 4](../../scans/p0341/b004.png)](../../scans/p0341/b004.png)

of the differential equation

[![Original typesetting on page 316, passage 5](../../scans/p0341/b005.png)](../../scans/p0341/b005.png)

1. The <img class="inline-scan" src="../scans/reflow-inline/p0341/i005-3.png" alt="Original inline notation, page 316" width="426" height="79" style="width:5.497em;height:auto;vertical-align:-0.284em"> satisfies the equation

[![Original typesetting, page 316](../scans/reflow-bands/p0341/b006-0.png)](../scans/reflow-bands/p0341/b006-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0341/b006-1.png" alt="Printed notation, page 316" width="373" height="81" style="width:4.813em;height:auto;vertical-align:-0.314em"> is continuous, either <img class="inline-scan" src="../scans/reflow-bands/p0341/b006-2.png" alt="Printed notation, page 316" width="773" height="81" style="width:9.974em;height:auto;vertical-align:-0.288em">

<a id="page-342"></a>

## Page 317

[Original page](../../scans/p0342.png)

[![Original typesetting on page 317, passage 1](../../scans/p0342/b001.png)](../../scans/p0342/b001.png)

<img class="inline-scan" src="../../scans/p0342/i001.png" alt="Original inline notation, page 317" width="58" height="54" style="width:0.748em;height:auto;vertical-align:-0.013em"> If a differentiable <img class="inline-scan" src="../../scans/p0342/i002.png" alt="Original inline notation, page 317" width="426" height="79" style="width:5.497em;height:auto;vertical-align:-0.284em"> satisfies the equation

[![Original typesetting on page 317, passage 2](../../scans/p0342/b002.png)](../../scans/p0342/b002.png)

<img class="inline-scan" src="../../scans/p0342/i003.png" alt="Original inline notation, page 317" width="57" height="55" style="width:0.735em;height:auto;vertical-align:-0.039em"> Prove that if <img class="inline-scan" src="../../scans/p0342/i004.png" alt="Original inline notation, page 317" width="144" height="82" style="width:1.856em;height:auto;vertical-align:-0.309em"> is continuous and

[![Original typesetting on page 317, passage 3](../../scans/p0342/b003.png)](../../scans/p0342/b003.png)

then <i>f</i>(<i>x</i>) is identically zero.

[![Original typesetting on page 317, passage 4](../scans/p0342/b004.png)](../scans/p0342/b004.png)

1. Prove the formula

[![Original typesetting, page 317](../scans/reflow-bands/p0342/b005-0.png)](../scans/reflow-bands/p0342/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0342/b005-1.png" alt="Printed notation, page 317" width="61" height="57" style="width:0.787em;height:auto;vertical-align:-0.056em"> Calculate the area bounded by the catenary <img class="inline-scan" src="../scans/reflow-bands/p0342/b005-2.png" alt="Printed notation, page 317" width="382" height="79" style="width:4.929em;height:auto;vertical-align:-0.198em"> the ordinates

[![Original typesetting, page 317](../scans/reflow-bands/p0342/b005-3.png)](../scans/reflow-bands/p0342/b005-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0342/b005-4.png" alt="Printed notation, page 317" width="60" height="57" style="width:0.774em;height:auto;vertical-align:-0.031em"> Given the parabola <img class="inline-scan" src="../scans/reflow-bands/p0342/b005-5.png" alt="Printed notation, page 317" width="574" height="83" style="width:7.406em;height:auto;vertical-align:-0.289em"> and a point <img class="inline-scan" src="../scans/reflow-bands/p0342/b005-6.png" alt="Printed notation, page 317" width="531" height="71" style="width:6.852em;height:auto;vertical-align:-0.160em"> within it <img class="inline-scan" src="../scans/reflow-bands/p0342/b005-7.png" alt="Printed notation, page 317" width="367" height="85" style="width:4.735em;height:auto;vertical-align:-0.327em"> find the shortest path (consisting of two line segments)

[![Original typesetting, page 317](../scans/reflow-bands/p0342/b005-8.png)](../scans/reflow-bands/p0342/b005-8.png)

normal to the parabola, and that <img class="inline-scan" src="../../scans/p0342/i007.png" alt="Original inline notation, page 317" width="106" height="66" style="width:1.368em;height:auto;vertical-align:-0.181em"> is parallel to the axis of the parabola (principle of the parabolic mirror).

<img class="inline-scan" src="../../scans/p0342/i008.png" alt="Original inline notation, page 317" width="58" height="54" style="width:0.748em;height:auto;vertical-align:-0.013em"> Among all triangles with given base and given vertical angle, the isosceles triangle has the maximum area.

<img class="inline-scan" src="../../scans/p0342/i009.png" alt="Original inline notation, page 317" width="57" height="55" style="width:0.735em;height:auto;vertical-align:-0.013em"> Among all triangles with given base and given area, the isosceles triangle has the maximum vertical angle.

<img class="inline-scan" src="../../scans/p0342/i010.png" alt="Original inline notation, page 317" width="91" height="56" style="width:1.174em;height:auto;vertical-align:0.000em"> Among all triangles with given area, the equilateral triangle has the least perimeter.

<img class="inline-scan" src="../../scans/p0342/i011.png" alt="Original inline notation, page 317" width="91" height="56" style="width:1.174em;height:auto;vertical-align:-0.013em"> Among all triangles with given perimeter the equilateral triangle has the maximum area.

<img class="inline-scan" src="../../scans/p0342/i012.png" alt="Original inline notation, page 317" width="91" height="57" style="width:1.174em;height:auto;vertical-align:-0.026em"> Among all triangles inscribed in a circle the equilateral triangle has the maximum area.

[![Original typesetting on page 317, passage 6](../../scans/p0342/b006.png)](../../scans/p0342/b006.png)

<a id="page-343"></a>

## Page 318

[Original page](../../scans/p0343.png)

<img class="inline-scan" src="../scans/reflow-bands/p0343/b001-0.png" alt="Printed notation, page 318" width="60" height="57" style="width:0.766em;height:auto;vertical-align:-0.043em"> Prove the inequality <img class="inline-scan" src="../scans/reflow-bands/p0343/b001-1.png" alt="Printed notation, page 318" width="1116" height="76" style="width:14.247em;height:auto;vertical-align:-0.209em"> <img class="inline-scan" src="../scans/reflow-bands/p0343/b001-2.png" alt="Printed notation, page 318" width="93" height="56" style="width:1.187em;height:auto;vertical-align:-0.042em"> Prove that <img class="inline-scan" src="../scans/reflow-bands/p0343/b001-3.png" alt="Printed notation, page 318" width="761" height="75" style="width:9.715em;height:auto;vertical-align:-0.208em">

[![Original typesetting, page 318](../scans/reflow-bands/p0343/b001-4.png)](../scans/reflow-bands/p0343/b001-4.png)

<img class="inline-scan" src="../scans/reflow-bands/p0343/b001-5.png" alt="Printed notation, page 318" width="131" height="58" style="width:1.672em;height:auto;vertical-align:-0.018em"> Given <img class="inline-scan" src="../scans/reflow-bands/p0343/b001-6.png" alt="Printed notation, page 318" width="937" height="74" style="width:11.962em;height:auto;vertical-align:-0.222em"> determine the minimum of

[![Original typesetting, page 318](../scans/reflow-bands/p0343/b001-7.png)](../scans/reflow-bands/p0343/b001-7.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0343/i001-2.png" alt="Original inline notation, page 318" width="210" height="58" style="width:2.681em;height:auto;vertical-align:-0.064em"> Use the result to prove by mathematical induction that <img class="inline-scan" src="../../scans/p0343/i002.png" alt="Original inline notation, page 318" width="102" height="72" style="width:1.302em;height:auto;vertical-align:-0.191em">

[![Original typesetting on page 318, passage 2](../../scans/p0343/b002.png)](../../scans/p0343/b002.png)

<img class="inline-scan" src="../../scans/p0343/i003.png" alt="Original inline notation, page 318" width="91" height="55" style="width:1.162em;height:auto;vertical-align:0.000em"> Sketch the graph of the function

[![Original typesetting on page 318, passage 3](../../scans/p0343/b003.png)](../../scans/p0343/b003.png)

Show that the function is continuous at <img class="inline-scan" src="../../scans/p0343/i004.png" alt="Original inline notation, page 318" width="212" height="56" style="width:2.706em;height:auto;vertical-align:-0.026em"> Has the function maxima, minima, or points of inflection?

<img class="inline-scan" src="../../scans/p0343/i005.png" alt="Original inline notation, page 318" width="128" height="57" style="width:1.634em;height:auto;vertical-align:-0.026em"> Find the least value <img class="inline-scan" src="../../scans/p0343/i006.png" alt="Original inline notation, page 318" width="35" height="33" style="width:0.447em;height:auto;vertical-align:0.026em"> such that

[![Original typesetting on page 318, passage 4](../../scans/p0343/b004.png)](../../scans/p0343/b004.png)

<img class="inline-scan" src="../../scans/p0343/i007.png" alt="Original inline notation, page 318" width="255" height="70" style="width:3.255em;height:auto;vertical-align:-0.191em"> Find the point such that the sum of the distances to the three sides of a triangle is a minimum.

[![Original typesetting, page 318](../scans/reflow-bands/p0343/b005-0.png)](../scans/reflow-bands/p0343/b005-0.png)

minimum.

[![Original typesetting, page 318](../scans/reflow-bands/p0343/b005-1.png)](../scans/reflow-bands/p0343/b005-1.png)

its endpoints.

<img class="inline-scan" src="../scans/reflow-bands/p0343/b005-2.png" alt="Printed notation, page 318" width="88" height="70" style="width:1.123em;height:auto;vertical-align:-0.183em"> The graph lies below the tangent at any point within <img class="inline-scan" src="../scans/reflow-bands/p0343/b005-3.png" alt="Printed notation, page 318" width="186" height="71" style="width:2.374em;height:auto;vertical-align:-0.157em">

[![Original typesetting, page 318](../scans/reflow-bands/p0343/b005-4.png)](../scans/reflow-bands/p0343/b005-4.png)

<a id="page-344"></a>

## Page 319

[Original page](../../scans/p0344.png)

<img class="inline-scan" src="../../scans/p0344/i001.png" alt="Original inline notation, page 319" width="86" height="70" style="width:1.122em;height:auto;vertical-align:-0.183em"> Show that the condition

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b001-0.png)](../scans/reflow-bands/p0344/b001-0.png)

for all <img class="inline-scan" src="../scans/reflow-bands/p0344/b001-1.png" alt="Printed notation, page 319" width="530" height="72" style="width:6.913em;height:auto;vertical-align:-0.200em"> is sufficient for <img class="inline-scan" src="../scans/reflow-bands/p0344/b001-2.png" alt="Printed notation, page 319" width="338" height="82" style="width:4.409em;height:auto;vertical-align:-0.317em">

<img class="inline-scan" src="../scans/reflow-inline/p0344/i002-1.png" alt="Original inline notation, page 319" width="128" height="68" style="width:1.670em;height:auto;vertical-align:-0.170em"> Let <img class="inline-scan" src="../scans/reflow-inline/p0344/i002-3.png" alt="Original inline notation, page 319" width="138" height="68" style="width:1.800em;height:auto;vertical-align:-0.170em"> be two positive numbers, <i>p</i> and <i>q</i> any nonzero numbers

[![Original typesetting on page 319, passage 2](../../scans/p0344/b002.png)](../../scans/p0344/b002.png)

inequality applies to this case, and becomes <img class="inline-scan" src="../scans/p0344/i004.png" alt="Original inline notation, page 319" width="261" height="70" style="width:3.404em;height:auto;vertical-align:-0.117em">

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b003-0.png)](../scans/reflow-bands/p0344/b003-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0344/b003-1.png" alt="Printed notation, page 319" width="98" height="57" style="width:1.278em;height:auto;vertical-align:-0.017em"> Prove the inequality

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b003-2.png)](../scans/reflow-bands/p0344/b003-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0344/b003-3.png" alt="Printed notation, page 319" width="687" height="70" style="width:8.961em;height:auto;vertical-align:-0.175em"> without reference to <img class="inline-scan" src="../scans/reflow-bands/p0344/b003-4.png" alt="Printed notation, page 319" width="266" height="71" style="width:3.470em;height:auto;vertical-align:-0.188em"> inequality, and show that

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b003-5.png)](../scans/reflow-bands/p0344/b003-5.png)

<img class="inline-scan" src="../scans/reflow-bands/p0344/b003-6.png" alt="Printed notation, page 319" width="343" height="81" style="width:4.474em;height:auto;vertical-align:-0.304em"> be continuous and positive on <img class="inline-scan" src="../scans/reflow-bands/p0344/b003-7.png" alt="Printed notation, page 319" width="163" height="71" style="width:2.126em;height:auto;vertical-align:-0.161em"> and let <img class="inline-scan" src="../scans/reflow-bands/p0344/b003-8.png" alt="Printed notation, page 319" width="83" height="57" style="width:1.083em;height:auto;vertical-align:-0.017em"> denote its maximum value. Prove

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b003-9.png)](../scans/reflow-bands/p0344/b003-9.png)

1. Let <i>f</i>(<i>x</i>) be a continuous function vanishing, together with its first derivative, for <img class="inline-scan" src="../../scans/p0344/i006.png" alt="Original inline notation, page 319" width="211" height="56" style="width:2.752em;height:auto;vertical-align:-0.039em"> Show that <img class="inline-scan" src="../../scans/p0344/i007.png" alt="Original inline notation, page 319" width="140" height="81" style="width:1.826em;height:auto;vertical-align:-0.326em"> vanishes to a higher order than <img class="inline-scan" src="../scans/p0344/i008.png" alt="Original inline notation, page 319" width="137" height="46" style="width:1.787em;height:auto;vertical-align:-0.052em">

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b004-0.png)](../scans/reflow-bands/p0344/b004-0.png)

when <img class="inline-scan" src="../scans/reflow-bands/p0344/b004-1.png" alt="Printed notation, page 319" width="345" height="76" style="width:4.500em;height:auto;vertical-align:-0.214em"> is of the same order of magnitude as <img class="inline-scan" src="../scans/reflow-bands/p0344/b004-2.png" alt="Printed notation, page 319" width="183" height="67" style="width:2.387em;height:auto;vertical-align:-0.149em"> when <img class="inline-scan" src="../scans/reflow-bands/p0344/b004-3.png" alt="Printed notation, page 319" width="243" height="43" style="width:3.170em;height:auto;vertical-align:-0.005em">

<img class="inline-scan" src="../../scans/p0344/i009.png" alt="Original inline notation, page 319" width="90" height="58" style="width:1.174em;height:auto;vertical-align:0.000em"> Prove that <img class="inline-scan" src="../../scans/p0344/i010.png" alt="Original inline notation, page 319" width="62" height="53" style="width:0.809em;height:auto;vertical-align:0.013em"> is not a rational function. <img class="inline-scan" src="../../scans/p0344/i011.png" alt="Original inline notation, page 319" width="91" height="58" style="width:1.187em;height:auto;vertical-align:0.000em"> Prove that <img class="inline-scan" src="../../scans/p0344/i012.png" alt="Original inline notation, page 319" width="63" height="54" style="width:0.822em;height:auto;vertical-align:0.000em"> cannot satisfy an algebraic equation with polynomials in <i>x</i> as coefficients.

<img class="inline-scan" src="../scans/reflow-bands/p0344/b005-0.png" alt="Printed notation, page 319" width="60" height="57" style="width:0.783em;height:auto;vertical-align:-0.018em"> If the order of magnitude of the positive function <img class="inline-scan" src="../scans/reflow-bands/p0344/b005-1.png" alt="Printed notation, page 319" width="502" height="83" style="width:6.548em;height:auto;vertical-align:-0.305em"> is

[![Original typesetting, page 319](../scans/reflow-bands/p0344/b005-2.png)](../scans/reflow-bands/p0344/b005-2.png)

<a id="page-345"></a>

## Page 320

[Original page](../../scans/p0345.png)

[![Original typesetting on page 320, passage 1](../../scans/p0345/b001.png)](../../scans/p0345/b001.png)

<img class="inline-scan" src="../../scans/p0345/i001.png" alt="Original inline notation, page 320" width="91" height="57" style="width:1.174em;height:auto;vertical-align:-0.065em"> Find the limit of

[![Original typesetting, page 320](../scans/reflow-bands/p0345/b002-0.png)](../scans/reflow-bands/p0345/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0345/b002-1.png" alt="Printed notation, page 320" width="253" height="60" style="width:3.265em;height:auto;vertical-align:-0.082em"> is any real number greater than <img class="inline-scan" src="../scans/reflow-bands/p0345/b002-2.png" alt="Printed notation, page 320" width="118" height="69" style="width:1.523em;height:auto;vertical-align:-0.185em"> evaluate

[![Original typesetting, page 320](../scans/reflow-bands/p0345/b002-3.png)](../scans/reflow-bands/p0345/b002-3.png)

<img class="inline-scan" src="../../scans/p0345/i002.png" alt="Original inline notation, page 320" width="54" height="54" style="width:0.697em;height:auto;vertical-align:-0.077em"> Show that for all odd positive values of <img class="inline-scan" src="../../scans/p0345/i003.png" alt="Original inline notation, page 320" width="37" height="38" style="width:0.477em;height:auto;vertical-align:-0.026em"> the integral <img class="inline-scan" src="../../scans/p0345/i004.png" alt="Original inline notation, page 320" width="342" height="85" style="width:4.413em;height:auto;vertical-align:-0.232em"> can be evaluated in terms of elementary functions.

[![Original typesetting, page 320](../scans/reflow-bands/p0345/b003-0.png)](../scans/reflow-bands/p0345/b003-0.png)

constructed).

[![Original typesetting, page 320](../scans/reflow-bands/p0345/b003-1.png)](../scans/reflow-bands/p0345/b003-1.png)

<img class="inline-scan" src="../scans/reflow-inline/p0345/i005-1.png" alt="Original inline notation, page 320" width="90" height="58" style="width:1.161em;height:auto;vertical-align:-0.039em"> Problem 3 gives a formula for the second iterated integral. Prove that the <img class="inline-scan" src="../scans/reflow-inline/p0345/i006-2.png" alt="Original inline notation, page 320" width="104" height="58" style="width:1.342em;height:auto;vertical-align:-0.039em"> iterated integral of <img class="inline-scan" src="../../scans/p0345/i007.png" alt="Original inline notation, page 320" width="139" height="79" style="width:1.794em;height:auto;vertical-align:-0.284em"> is given by

[![Original typesetting on page 320, passage 4](../../scans/p0345/b004.png)](../../scans/p0345/b004.png)

<img class="inline-scan" src="../../scans/p0345/i008.png" alt="Original inline notation, page 320" width="58" height="56" style="width:0.748em;height:auto;vertical-align:-0.026em"> Obtain a recursive formula for

[![Original typesetting on page 320, passage 5](../../scans/p0345/b005.png)](../../scans/p0345/b005.png)

and use this relation to integrate

[![Original typesetting on page 320, passage 6](../../scans/p0345/b006.png)](../../scans/p0345/b006.png)

<a id="page-346"></a>

## Page 321

[Original page](../../scans/p0346.png)

[![Original typesetting on page 321, passage 1](../../scans/p0346/b001.png)](../../scans/p0346/b001.png)

<img class="inline-scan" src="../../scans/p0346/i001.png" alt="Original inline notation, page 321" width="57" height="55" style="width:0.752em;height:auto;vertical-align:0.013em"> Use the partial fraction expansion to prove Newton's formulas

[![Original typesetting, page 321](../scans/reflow-bands/p0346/b002-0.png)](../scans/reflow-bands/p0346/b002-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0346/b002-1.png" alt="Printed notation, page 321" width="141" height="81" style="width:1.859em;height:auto;vertical-align:-0.348em"> is a <img class="inline-scan" src="../scans/reflow-bands/p0346/b002-2.png" alt="Printed notation, page 321" width="371" height="80" style="width:4.892em;height:auto;vertical-align:-0.361em"> of the form <img class="inline-scan" src="../scans/reflow-bands/p0346/b002-3.png" alt="Printed notation, page 321" width="607" height="81" style="width:8.004em;height:auto;vertical-align:-0.296em"> with distinct

[![Original typesetting, page 321](../scans/reflow-bands/p0346/b002-4.png)](../scans/reflow-bands/p0346/b002-4.png)

transforms the integral

[![Original typesetting on page 321, passage 3](../../scans/p0346/b003.png)](../../scans/p0346/b003.png)

into an integral of similar type, and that if the biquadratic

[![Original typesetting on page 321, passage 4](../../scans/p0346/b004.png)](../../scans/p0346/b004.png)

has no repeated factors, neither has the new biquadratic in <img class="inline-scan" src="../../scans/p0346/i002.png" alt="Original inline notation, page 321" width="24" height="47" style="width:0.316em;height:auto;vertical-align:-0.040em"> which takes its place. Prove that the same is true for

[![Original typesetting, page 321](../scans/reflow-bands/p0346/b005-0.png)](../scans/reflow-bands/p0346/b005-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0346/b005-1.png" alt="Printed notation, page 321" width="56" height="56" style="width:0.738em;height:auto;vertical-align:-0.005em"> is a rational function.

<img class="inline-scan" src="../scans/reflow-bands/p0346/b005-2.png" alt="Printed notation, page 321" width="60" height="57" style="width:0.788em;height:auto;vertical-align:-0.005em"> The function

[![Original typesetting, page 321](../scans/reflow-bands/p0346/b005-3.png)](../scans/reflow-bands/p0346/b005-3.png)

is known as the <img class="inline-scan" src="../scans/reflow-bands/p0346/b005-4.png" alt="Printed notation, page 321" width="218" height="81" style="width:2.843em;height:auto;vertical-align:-0.279em"> <em>integral</em> <img class="inline-scan" src="../scans/reflow-bands/p0346/b005-5.png" alt="Printed notation, page 321" width="185" height="80" style="width:2.413em;height:auto;vertical-align:-0.292em"> <em>first kind.</em>

[![Original typesetting, page 321](../scans/reflow-bands/p0346/b005-6.png)](../scans/reflow-bands/p0346/b005-6.png)

inverse.

<img class="inline-scan" src="../scans/reflow-bands/p0346/b005-7.png" alt="Printed notation, page 321" width="445" height="74" style="width:5.868em;height:auto;vertical-align:-0.163em"> denote the inverse of <img class="inline-scan" src="../scans/reflow-bands/p0346/b005-8.png" alt="Printed notation, page 321" width="147" height="74" style="width:1.938em;height:auto;vertical-align:-0.202em"> Prove <img class="inline-scan" src="../scans/reflow-bands/p0346/b005-9.png" alt="Printed notation, page 321" width="635" height="74" style="width:8.374em;height:auto;vertical-align:-0.202em"> where <img class="inline-scan" src="../scans/reflow-inline/p0346/i003-1.png" alt="Original printed text, page 321" width="158" height="70" style="width:2.084em;height:auto;vertical-align:-0.171em"> is defined on <img class="inline-scan" src="../scans/reflow-inline/p0346/i004-2.png" alt="Original printed text, page 321" width="220" height="79" style="width:2.901em;height:auto;vertical-align:-0.303em"> footnote 3.

<a id="page-347"></a>

## Page 322

[Original page](../../scans/p0347.png)

[![Original typesetting, page 322](../scans/reflow-bands/p0347/b001-0.png)](../scans/reflow-bands/p0347/b001-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0347/b001-1.png" alt="Printed notation, page 322" width="375" height="71" style="width:4.688em;height:auto;vertical-align:-0.167em"> is a fixed positive number, prove that

[![Original typesetting, page 322](../scans/reflow-bands/p0347/b001-2.png)](../scans/reflow-bands/p0347/b001-2.png)

<img class="inline-scan" src="../../scans/p0347/i001.png" alt="Original inline notation, page 322" width="328" height="81" style="width:4.100em;height:auto;vertical-align:-0.288em"> is continuous in the interval <img class="inline-scan" src="../../scans/p0347/i002.png" alt="Original inline notation, page 322" width="424" height="67" style="width:5.300em;height:auto;vertical-align:-0.175em"> prove that

[![Original typesetting on page 322, passage 2](../../scans/p0347/b002.png)](../../scans/p0347/b002.png)

<img class="inline-scan" src="../../scans/p0347/i003.png" alt="Original inline notation, page 322" width="59" height="57" style="width:0.738em;height:auto;vertical-align:-0.013em"> By reference to the Problem <img class="inline-scan" src="../../scans/p0347/i004.png" alt="Original inline notation, page 322" width="54" height="67" style="width:0.675em;height:auto;vertical-align:-0.138em"> show that

[![Original typesetting, page 322](../scans/reflow-bands/p0347/b003-0.png)](../scans/reflow-bands/p0347/b003-0.png)

tends to a limit <img class="inline-scan" src="../scans/reflow-bands/p0347/b003-1.png" alt="Printed notation, page 322" width="412" height="58" style="width:5.150em;height:auto;vertical-align:-0.005em"> and a limit <img class="inline-scan" src="../scans/reflow-bands/p0347/b003-2.png" alt="Printed notation, page 322" width="378" height="69" style="width:4.725em;height:auto;vertical-align:-0.143em"> show that

[![Original typesetting, page 322](../scans/reflow-bands/p0347/b003-3.png)](../scans/reflow-bands/p0347/b003-3.png)

<a id="page-348"></a>

## Page 323

[Original page](../../scans/p0348.png)

<img class="inline-scan" src="../../scans/p0348/i001.png" alt="Original inline notation, page 323" width="92" height="57" style="width:1.174em;height:auto;vertical-align:-0.013em"> Obtain the following expressions for the gamma function:

[![Original typesetting, page 323](../scans/reflow-bands/p0348/b001-0.png)](../scans/reflow-bands/p0348/b001-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0348/b001-1.png" alt="Printed notation, page 323" width="62" height="57" style="width:0.791em;height:auto;vertical-align:-0.031em"> Without using the addition formulas prove that <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-2.png" alt="Printed notation, page 323" width="166" height="44" style="width:2.119em;height:auto;vertical-align:-0.056em"> is an even function

[![Original typesetting, page 323](../scans/reflow-bands/p0348/b001-3.png)](../scans/reflow-bands/p0348/b001-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0348/b001-4.png" alt="Printed notation, page 323" width="225" height="73" style="width:2.872em;height:auto;vertical-align:-0.183em"> Prove for some positive <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-5.png" alt="Printed notation, page 323" width="40" height="58" style="width:0.511em;height:auto;vertical-align:-0.030em"> that <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-6.png" alt="Printed notation, page 323" width="827" height="62" style="width:10.557em;height:auto;vertical-align:-0.068em"> <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-7.png" alt="Printed notation, page 323" width="89" height="72" style="width:1.134em;height:auto;vertical-align:-0.184em"> Prove if <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-8.png" alt="Printed notation, page 323" width="851" height="68" style="width:10.839em;height:auto;vertical-align:-0.145em"> that

[![Original typesetting, page 323](../scans/reflow-bands/p0348/b001-9.png)](../scans/reflow-bands/p0348/b001-9.png)

<img class="inline-scan" src="../scans/reflow-bands/p0348/b001-10.png" alt="Printed notation, page 323" width="84" height="71" style="width:1.072em;height:auto;vertical-align:-0.170em"> Combining the results <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-11.png" alt="Printed notation, page 323" width="348" height="72" style="width:4.443em;height:auto;vertical-align:-0.196em"> prove that <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-12.png" alt="Printed notation, page 323" width="165" height="44" style="width:2.106em;height:auto;vertical-align:-0.068em"> has a zero. <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-13.png" alt="Printed notation, page 323" width="272" height="60" style="width:3.472em;height:auto;vertical-align:-0.056em"> be the smallest positive zero of <img class="inline-scan" src="../scans/reflow-bands/p0348/b001-14.png" alt="Printed notation, page 323" width="183" height="44" style="width:2.336em;height:auto;vertical-align:-0.069em"> Prove that

[![Original typesetting, page 323](../scans/reflow-bands/p0348/b001-15.png)](../scans/reflow-bands/p0348/b001-15.png)

<img class="inline-scan" src="../../scans/p0348/i002.png" alt="Original inline notation, page 323" width="59" height="56" style="width:0.753em;height:auto;vertical-align:-0.026em"> Fill in the steps of the following indirect proof that <img class="inline-scan" src="../../scans/p0348/i003.png" alt="Original inline notation, page 323" width="165" height="42" style="width:2.106em;height:auto;vertical-align:-0.026em"> has a zero: <img class="inline-scan" src="../scans/reflow-inline/p0348/i004-1.png" alt="Original inline notation, page 323" width="90" height="70" style="width:1.149em;height:auto;vertical-align:-0.179em"> If <img class="inline-scan" src="../scans/reflow-inline/p0348/i004-3.png" alt="Original inline notation, page 323" width="165" height="70" style="width:2.106em;height:auto;vertical-align:-0.179em"> has no zeros, then <img class="inline-scan" src="../../scans/p0348/i005.png" alt="Original inline notation, page 323" width="151" height="58" style="width:1.928em;height:auto;vertical-align:-0.038em"> is monotonically increasing for <img class="inline-scan" src="../../scans/p0348/i006.png" alt="Original inline notation, page 323" width="213" height="65" style="width:2.719em;height:auto;vertical-align:-0.128em"> <img class="inline-scan" src="../../scans/p0348/i007.png" alt="Original inline notation, page 323" width="86" height="69" style="width:1.098em;height:auto;vertical-align:-0.166em"> The functions <img class="inline-scan" src="../scans/reflow-inline/p0348/i008-1.png" alt="Original inline notation, page 323" width="150" height="59" style="width:1.915em;height:auto;vertical-align:-0.051em"> and <img class="inline-scan" src="../scans/reflow-inline/p0348/i008-3.png" alt="Original inline notation, page 323" width="164" height="59" style="width:2.094em;height:auto;vertical-align:-0.051em"> are bounded from above and below. <img class="inline-scan" src="../../scans/p0348/i009.png" alt="Original inline notation, page 323" width="83" height="69" style="width:1.060em;height:auto;vertical-align:-0.153em"> The limit of <img class="inline-scan" src="../scans/p0348/i010.png" alt="Original inline notation, page 323" width="304" height="58" style="width:3.881em;height:auto;vertical-align:-0.038em"> tends to infinity exists and is positive.

[![Original typesetting on page 323, passage 2](../../scans/p0348/b002.png)](../../scans/p0348/b002.png)

stands in contradiction to <img class="inline-scan" src="../../scans/p0348/i011.png" alt="Original inline notation, page 323" width="105" height="70" style="width:1.340em;height:auto;vertical-align:-0.179em">

[![Original typesetting, page 323](../scans/reflow-bands/p0348/b003-0.png)](../scans/reflow-bands/p0348/b003-0.png)

when <img class="inline-scan" src="../scans/reflow-bands/p0348/b003-1.png" alt="Printed notation, page 323" width="317" height="80" style="width:4.047em;height:auto;vertical-align:-0.312em"> Here, we employ

[![Original typesetting, page 323](../scans/reflow-bands/p0348/b003-2.png)](../scans/reflow-bands/p0348/b003-2.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0348/b003-3.png" alt="Printed notation, page 323" width="42" height="69" style="width:0.536em;height:auto;vertical-align:-0.171em"> is any function of <img class="inline-scan" src="../scans/reflow-bands/p0348/b003-4.png" alt="Printed notation, page 323" width="235" height="60" style="width:3.000em;height:auto;vertical-align:-0.031em"> is a constant.

<img class="inline-scan" src="../../scans/p0348/i012.png" alt="Original inline notation, page 323" width="55" height="53" style="width:0.702em;height:auto;vertical-align:0.013em"> A smooth closed curve <img class="inline-scan" src="../../scans/p0348/i013.png" alt="Original inline notation, page 323" width="53" height="54" style="width:0.677em;height:auto;vertical-align:0.000em"> is said to be convex if it lies wholly to one side of each tangent. Show that for the triangle of minimum area circumscribed about <i>Z</i> that each side is tangent to <img class="inline-scan" src="../../scans/p0348/i015.png" alt="Original inline notation, page 323" width="53" height="54" style="width:0.677em;height:auto;vertical-align:0.000em"> at its <img class="inline-scan" src="../scans/p0348/i016.png" alt="Original inline notation, page 323" width="314" height="79" style="width:4.009em;height:auto;vertical-align:-0.281em">
