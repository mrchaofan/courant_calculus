# Chapter 5. Taylor’s Expansion

<a id="page-465"></a>

## Page 440

[Original page](../../scans/p0465.png)

### 5.1 Introduction: Power Series {#chapter-05-s1}

It was a great triumph in the early years of Calculus when Newton and others discovered that many known functions could be expressed as “polynomials of infinite order” or “power series,” with coefficients formed by elegant transparent laws. The geometrical series for <img class="inline-scan" src="../../scans/openings/465-series1.png" alt="1/(1 − x)" width="324" height="85" style="width:3.840em;height:auto;vertical-align:-0.252em"> or <img class="inline-scan" src="../../scans/openings/465-series2.png" alt="1/(1 + x²)" width="350" height="84" style="width:4.148em;height:auto;vertical-align:-0.214em">

[![Equations (1) and (1a). The geometric series for 1/(1 − x) and 1/(1 + x²).](../../scans/openings/465-geometric.png)](../../scans/openings/465-geometric.png)

valid for the open interval <img class="inline-scan" src="../../scans/openings/465-interval.png" alt="|x| &lt; 1," width="270" height="80" style="width:3.200em;height:auto;vertical-align:-0.228em"> are prototypes (see Chapter 1, p. 67).

Similar expansions of the form

[![Power series in x, written as a sum and in sigma notation.](../../scans/openings/465-power.png)](../../scans/openings/465-power.png)

with numerical coefficients <img class="inline-scan" src="../../scans/openings/465-coeff.png" alt="aν," width="89" height="61" style="width:1.055em;height:auto;vertical-align:-0.232em"> will be derived in this chapter for many other functions.

The following are striking examples:

[![The series expansions of eˣ, sin x, and cos x.](../../scans/openings/465-exp.png)](../../scans/openings/465-exp.png)

These series expansions are valid for all *x*.

<a id="page-466"></a>

## Page 441

[Original page](../../scans/p0466.png)

*Newton's General Binomial Theorem.* The expansion

[![Original typesetting on page 441, passage 1](../../scans/p0466/b001.png)](../../scans/p0466/b001.png)

To explain the precise meaning of such expansions, we consider the

[![Original typesetting on page 441, passage 2](../../scans/p0466/b002.png)](../../scans/p0466/b002.png)

the series, <img class="inline-scan" src="../scans/p0466/i001.png" alt="Original inline notation, page 441" width="236" height="63" style="width:2.832em;height:auto;vertical-align:-0.036em"> *''partial sum,"*

[![Original typesetting on page 441, passage 3](../../scans/p0466/b003.png)](../../scans/p0466/b003.png)

The formula

[![Original typesetting on page 441, passage 4](../../scans/p0466/b004.png)](../../scans/p0466/b004.png)

the *"remainder"* of the series, measures the precision with which <img class="inline-scan" src="../../scans/p0466/i002.png" alt="Original inline notation, page 441" width="149" height="78" style="width:1.770em;height:auto;vertical-align:-0.214em"> is approximated by the polynomial <img class="inline-scan" src="../scans/p0466/i003.png" alt="Original inline notation, page 441" width="359" height="79" style="width:4.265em;height:auto;vertical-align:-0.202em"> For example,

[![Original typesetting on page 441, passage 5](../../scans/p0466/b005.png)](../../scans/p0466/b005.png)

is a task of both theoretical and practical importance.

In this chapter we are concerned with such expansions for a wide class of functions, including all the "elementary" transcendental functions. It is a striking fact that in these expansions of transcendental functions the coefficients are elegant expressions in terms of integers. The approach to these expansions will be by *Taylor's theorem;* later

[![Original typesetting on page 441, passage 6](../scans/p0466/b006.png)](../scans/p0466/b006.png)

power series.

It should be emphasized that often just as for the. geometrical series <img class="inline-scan" src="../scans/p0466/i004.png" alt="Original inline notation, page 441" width="421" height="84" style="width:5.002em;height:auto;vertical-align:-0.261em"> the infinite expansion is not valid outside some interval

<a id="page-467"></a>

## Page 442

[Original page](../../scans/p0467.png)

[![Original typesetting on page 442, passage 1](../../scans/p0467/b001.png)](../../scans/p0467/b001.png)

though the function represented by the series is well defined outside this interval.

### 5.2 Expansion of the Logarithm and the Inverse Tangent {#chapter-05-s2}

[![Original typesetting on page 442, passage 2](../../scans/p0467/b002.png)](../../scans/p0467/b002.png)

As simple examples we first derive expansions of the logarithmic and the inverse tangent functions by integration, from the geometric

[![Original typesetting on page 442, passage 3](../../scans/p0467/b003.png)](../../scans/p0467/b003.png)

We substitute this sum for the integrand in the formula

[![Original typesetting on page 442, passage 4](../../scans/p0467/b004.png)](../../scans/p0467/b004.png)

and integrate term by term, obtaining for <img class="inline-scan" src="../../scans/p0467/i001.png" alt="Original inline notation, page 442" width="200" height="69" style="width:2.330em;height:auto;vertical-align:-0.105em">

[![Original typesetting on page 442, passage 5](../../scans/p0467/b005.png)](../../scans/p0467/b005.png)

and the remainder <img class="inline-scan" src="../../scans/p0467/i002.png" alt="Original inline notation, page 442" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.198em"> indicates the "error" of this approximation.

To appraise the accuracy of this approximation we estimate the <img class="inline-scan" src="../scans/p0467/i003.png" alt="Original inline notation, page 442" width="510" height="96" style="width:5.942em;height:auto;vertical-align:-0.256em"> If we at first suppose that <img class="inline-scan" src="../../scans/p0467/i004.png" alt="Original inline notation, page 442" width="465" height="75" style="width:5.417em;height:auto;vertical-align:-0.163em"> then in the

[![Original typesetting on page 442, passage 6](../../scans/p0467/b006.png)](../../scans/p0467/b006.png)

<img class="inline-scan" src="../../scans/p0467/i005.png" alt="Original inline notation, page 442" width="280" height="59" style="width:3.262em;height:auto;vertical-align:0.035em"> this remainder can be made as small as we wish by choosing <img class="inline-scan" src="../../scans/p0467/i006.png" alt="Original inline notation, page 442" width="39" height="40" style="width:0.454em;height:auto;vertical-align:0.012em">

<a id="page-468"></a>

## Page 443

[Original page](../../scans/p0468.png)

[![Original typesetting on page 443, passage 1](../../scans/p0468/b001.png)](../../scans/p0468/b001.png)

the integrand does not change sign and its absolute value does not

[![Original typesetting on page 443, passage 2](../../scans/p0468/b002.png)](../../scans/p0468/b002.png)

Hence again, if <img class="inline-scan" src="../../scans/p0468/i001.png" alt="Original inline notation, page 443" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.024em"> is fixed, the remainder is arbitrarily small when <img class="inline-scan" src="../scans/p0468/i002.png" alt="Original inline notation, page 443" width="124" height="64" style="width:1.503em;height:auto;vertical-align:-0.048em">

[![Original typesetting on page 443, passage 3](../../scans/p0468/b003.png)](../../scans/p0468/b003.png)

Summing up,

[![Original typesetting on page 443, passage 4](../../scans/p0468/b004.png)](../../scans/p0468/b004.png)

where the remainder <img class="inline-scan" src="../../scans/p0468/i003.png" alt="Original inline notation, page 443" width="94" height="75" style="width:1.139em;height:auto;vertical-align:-0.218em"> tends to zero as <img class="inline-scan" src="../../scans/p0468/i004.png" alt="Original inline notation, page 443" width="39" height="42" style="width:0.473em;height:auto;vertical-align:-0.012em"> increases, provided that <img class="inline-scan" src="../../scans/p0468/i005.png" alt="Original inline notation, page 443" width="42" height="39" style="width:0.509em;height:auto;vertical-align:0.012em">

[![Original typesetting on page 443, passage 5](../../scans/p0468/b005.png)](../../scans/p0468/b005.png)

In fact, this reasoning establishes a "uniform" estimate for the remainder, independent of <img class="inline-scan" src="../../scans/p0468/i006.png" alt="Original inline notation, page 443" width="42" height="38" style="width:0.509em;height:auto;vertical-align:0.024em"> and valid for all values of <img class="inline-scan" src="../../scans/p0468/i007.png" alt="Original inline notation, page 443" width="43" height="39" style="width:0.521em;height:auto;vertical-align:0.024em"> in the interval

[![Original typesetting on page 443, passage 6](../../scans/p0468/b006.png)](../../scans/p0468/b006.png)

The fact that the remainder <img class="inline-scan" src="../../scans/p0468/i008.png" alt="Original inline notation, page 443" width="96" height="75" style="width:1.164em;height:auto;vertical-align:-0.218em"> tends to zero in the half-open interval

[![Original typesetting on page 443, passage 7](../../scans/p0468/b007.png)](../../scans/p0468/b007.png)

remarkable formula

[![Original typesetting on page 443, passage 8](../../scans/p0468/b008.png)](../../scans/p0468/b008.png)

This is one of the relations whose discovery made a deep impression on the early pioneers of the calculus.

[![Original typesetting on page 443, passage 9](../../scans/p0468/b009.png)](../../scans/p0468/b009.png)

place of <img class="inline-scan" src="../scans/p0468/i009.png" alt="Original inline notation, page 443" width="257" height="79" style="width:3.115em;height:auto;vertical-align:-0.218em"> in order to obtain

[![Original typesetting on page 443, passage 10](../../scans/p0468/b010.png)](../../scans/p0468/b010.png)

<img class="inline-scan" src="../../scans/p0468/i010.png" alt="Original inline notation, page 443" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.349em"> We leave it as an exercise to the reader to ascertain that for all values of <img class="inline-scan" src="../../scans/p0468/i011.png" alt="Original inline notation, page 443" width="37" height="32" style="width:0.516em;height:auto;vertical-align:0.028em"> for which <img class="inline-scan" src="../../scans/p0468/i012.png" alt="Original inline notation, page 443" width="206" height="69" style="width:2.874em;height:auto;vertical-align:-0.153em"> the remainder not only fails to approach zero, but, in fact, that <img class="inline-scan" src="../scans/p0468/i013.png" alt="Original inline notation, page 443" width="392" height="69" style="width:5.470em;height:auto;vertical-align:-0.209em"> beyond all bounds as <img class="inline-scan" src="../../scans/p0468/i014.png" alt="Original inline notation, page 443" width="34" height="34" style="width:0.474em;height:auto;vertical-align:0.000em"> increases, so that for such values of <img class="inline-scan" src="../../scans/p0468/i015.png" alt="Original inline notation, page 443" width="37" height="32" style="width:0.516em;height:auto;vertical-align:0.028em"> the polynomial is not a good approximation of the logarithm and becomes worse with increasing <img class="inline-scan" src="../../scans/p0468/i016.png" alt="Original inline notation, page 443" width="51" height="35" style="width:0.712em;height:auto;vertical-align:0.000em">

<a id="page-469"></a>

## Page 444

[Original page](../../scans/p0469.png)

[![Original typesetting on page 444, passage 1](../../scans/p0469/b001.png)](../../scans/p0469/b001.png)

where the remainder <img class="inline-scan" src="../../scans/p0469/i001.png" alt="Original inline notation, page 444" width="93" height="88" style="width:1.094em;height:auto;vertical-align:-0.188em"> is given by

[![Original typesetting on page 444, passage 2](../../scans/p0469/b002.png)](../../scans/p0469/b002.png)

and where <img class="inline-scan" src="../../scans/p0469/i002.png" alt="Original inline notation, page 444" width="321" height="63" style="width:3.776em;height:auto;vertical-align:-0.024em"> is defined according to <img class="inline-scan" src="../scans/p0469/i003.png" alt="Original inline notation, page 444" width="238" height="83" style="width:2.800em;height:auto;vertical-align:-0.271em">

[![Original typesetting on page 444, passage 3](../../scans/p0469/b003.png)](../../scans/p0469/b003.png)

estimate of the integral that

[![Original typesetting on page 444, passage 4](../../scans/p0469/b004.png)](../../scans/p0469/b004.png)

thus the remainder <img class="inline-scan" src="../../scans/p0469/i004.png" alt="Original inline notation, page 444" width="91" height="87" style="width:1.071em;height:auto;vertical-align:-0.188em"> tends to zero as <img class="inline-scan" src="../../scans/p0469/i005.png" alt="Original inline notation, page 444" width="38" height="41" style="width:0.447em;height:auto;vertical-align:0.000em"> increases, a fact again expressed by writing the expansion as an infinite series:

[![Original typesetting on page 444, passage 5](../../scans/p0469/b005.png)](../../scans/p0469/b005.png)

is an advantage of this formula that as <img class="inline-scan" src="../../scans/p0469/i006.png" alt="Original inline notation, page 444" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.035em"> traverses the interval from

[![Original typesetting on page 444, passage 6](../../scans/p0469/b006.png)](../../scans/p0469/b006.png)

Thus, if the value of <img class="inline-scan" src="../../scans/p0469/i007.png" alt="Original inline notation, page 444" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.035em"> is suitably chosen, the series enables us to calculate the value of the logarithm of any positive number, with an error not exceeding the above estimate for <img class="inline-scan" src="../../scans/p0469/i008.png" alt="Original inline notation, page 444" width="111" height="88" style="width:1.306em;height:auto;vertical-align:-0.200em">

<img class="inline-scan" src="../scans/p0469/i009.png" alt="Original printed text, page 444" width="814" height="75" style="width:9.576em;height:auto;vertical-align:-0.188em">

We can treat the inverse. tangent in a way similar to that of the logarithm, starting with the formula

[![Original typesetting on page 444, passage 7](../../scans/p0469/b007.png)](../../scans/p0469/b007.png)

<a id="page-470"></a>

## Page 445

[Original page](../../scans/p0470.png)

we see at once that in the closed interval <img class="inline-scan" src="../../scans/p0470/i001.png" alt="Original inline notation, page 445" width="440" height="75" style="width:5.280em;height:auto;vertical-align:-0.168em"> the remainder <img class="inline-scan" src="../../scans/p0470/i002.png" alt="Original inline notation, page 445" width="95" height="75" style="width:1.140em;height:auto;vertical-align:-0.228em"> tends to zero as <img class="inline-scan" src="../../scans/p0470/i003.png" alt="Original inline notation, page 445" width="39" height="40" style="width:0.468em;height:auto;vertical-align:-0.012em"> increases, since

[![Original typesetting on page 445, passage 1](../../scans/p0470/b001.png)](../../scans/p0470/b001.png)

From the formula for the remainder we can also easily show that for

[![Original typesetting on page 445, passage 2](../../scans/p0470/b002.png)](../../scans/p0470/b002.png)

We have accordingly deduced the infinite series

[![Original typesetting on page 445, passage 3](../../scans/p0470/b003.png)](../../scans/p0470/b003.png)

an expression as remarkable as that found earlier for <img class="inline-scan" src="../../scans/p0470/i004.png" alt="Original inline notation, page 445" width="194" height="84" style="width:2.328em;height:auto;vertical-align:-0.276em">

### 5.3 Taylor’s Theorem {#chapter-05-s3}

[![Original typesetting on page 445, passage 4](../../scans/p0470/b004.png)](../../scans/p0470/b004.png)

Newton's pupil Taylor, observed that the elementary expansion of polynomials lends itself to a wide generalization for nonpolynomial functions, provided that these functions are sufficiently differentiable and that their domain is suitably restricted.

<img class="inline-scan" src="../../scans/p0470/i005.png" alt="Original inline notation, page 445" width="60" height="41" style="width:0.758em;height:auto;vertical-align:-0.038em"> *Taylor's Representation of Polynomials*

[![Original typesetting on page 445, passage 5](../../scans/p0470/b005.png)](../../scans/p0470/b005.png)

This is an entirely elementary algebraic formula concerning a polynomial in <img class="inline-scan" src="../../scans/p0470/i006.png" alt="Original inline notation, page 445" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.036em"> of order <img class="inline-scan" src="../scans/p0470/i007.png" alt="Original inline notation, page 445" width="203" height="64" style="width:2.436em;height:auto;vertical-align:-0.264em">

[![Original typesetting on page 445, passage 6](../../scans/p0470/b006.png)](../../scans/p0470/b006.png)

If we replace <img class="inline-scan" src="../scans/p0470/i008.png" alt="Original inline notation, page 445" width="558" height="84" style="width:6.696em;height:auto;vertical-align:-0.252em"> and expand each term in powers of <img class="inline-scan" src="../../scans/p0470/i009.png" alt="Original inline notation, page 445" width="60" height="75" style="width:0.720em;height:auto;vertical-align:-0.144em"> there results immediately a representation of the form

[![Original typesetting on page 445, passage 7](../../scans/p0470/b007.png)](../../scans/p0470/b007.png)

Taylor's formula is the relation

[![Original typesetting on page 445, passage 8](../../scans/p0470/b008.png)](../../scans/p0470/b008.png)

<a id="page-471"></a>

## Page 446

[Original page](../../scans/p0471.png)

variable, and apply the chain rule which shows that differentiation

[![Original typesetting on page 446, passage 1](../scans/p0471/b001.png)](../scans/p0471/b001.png)

Thus successively differentiating the formula <img class="inline-scan" src="../scans/p0471/i001.png" alt="Original inline notation, page 446" width="91" height="78" style="width:1.060em;height:auto;vertical-align:-0.186em"> with respect to hand

[![Original typesetting on page 446, passage 2](../scans/p0471/b002.png)](../scans/p0471/b002.png)

and therefore indeed the Taylor formula for polynomials:

[![Original typesetting on page 446, passage 3](../scans/p0471/b003.png)](../scans/p0471/b003.png)

<img class="inline-scan" src="../scans/p0471/i002.png" alt="Original inline notation, page 446" width="495" height="78" style="width:5.767em;height:auto;vertical-align:-0.198em"> derivative vanishes for a polynomial of degree <img class="inline-scan" src="../scans/p0471/i003.png" alt="Original inline notation, page 446" width="232" height="74" style="width:2.703em;height:auto;vertical-align:-0.151em"> thus our formula <img class="inline-scan" src="../scans/p0471/i004.png" alt="Original inline notation, page 446" width="92" height="79" style="width:1.072em;height:auto;vertical-align:-0.186em"> naturally terminates.

As stated the formula <img class="inline-scan" src="../scans/p0471/i005.png" alt="Original inline notation, page 446" width="92" height="78" style="width:1.072em;height:auto;vertical-align:-0.198em"> is nothing but an elementary algebraic

[![Original typesetting on page 446, passage 4](../scans/p0471/b004.png)](../scans/p0471/b004.png)

<img class="inline-scan" src="../scans/p0471/i006.png" alt="Original inline notation, page 446" width="59" height="62" style="width:0.730em;height:auto;vertical-align:-0.049em"> *Taylor's Formula for Nonpolynomial Functions*

Newton and his immediate pupils boldly applied formula <img class="inline-scan" src="../scans/p0471/i007.png" alt="Original inline notation, page 446" width="210" height="78" style="width:2.447em;height:auto;vertical-align:-0.186em"> nonpolynomial functions for which the expansion does not automatically stop at the <img class="inline-scan" src="../scans/p0471/i008.png" alt="Original inline notation, page 446" width="114" height="61" style="width:1.328em;height:auto;vertical-align:-0.012em"> term; instead they simply allowed <img class="inline-scan" src="../scans/p0471/i009.png" alt="Original inline notation, page 446" width="158" height="54" style="width:1.841em;height:auto;vertical-align:-0.023em"> increase to infinity, a procedure which for many of the important special functions will be justified later on.

<img class="inline-scan" src="../scans/p0471/i010.png" alt="Original printed text, page 446" width="483" height="83" style="width:5.627em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../scans/p0471/i011.png" alt="Original printed text, page 446" width="838" height="78" style="width:9.763em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../scans/p0471/i012.png" alt="Original printed text, page 446" width="533" height="64" style="width:6.210em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0471/i013.png" alt="Original printed text, page 446" width="477" height="63" style="width:5.557em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 446, passage 5](../scans/p0471/b005.png)](../scans/p0471/b005.png)

must account for the discrepancy by an additional "remainder" <img class="inline-scan" src="../scans/p0471/i014.png" alt="Original inline notation, page 446" width="113" height="76" style="width:1.317em;height:auto;vertical-align:-0.198em"> writing tentatively

[![Original typesetting on page 446, passage 6](../scans/p0471/b006.png)](../scans/p0471/b006.png)

in fact, <img class="inline-scan" src="../scans/p0471/i015.png" alt="Original inline notation, page 446" width="134" height="79" style="width:1.561em;height:auto;vertical-align:-0.198em"> is nothing but a definition of the corrective *remainder term* <img class="inline-scan" src="../scans/p0471/i016.png" alt="Original inline notation, page 446" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.198em"> and indicates the expectation that <img class="inline-scan" src="../scans/p0471/i017.png" alt="Original inline notation, page 446" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.186em"> might become small and tend to zero for <img class="inline-scan" src="../scans/p0471/i018.png" alt="Original inline notation, page 446" width="265" height="44" style="width:3.087em;height:auto;vertical-align:0.023em"> If the remainder indeed tends to zero, then the <img class="inline-scan" src="../scans/p0471/i019.png" alt="Original inline notation, page 446" width="441" height="78" style="width:5.138em;height:auto;vertical-align:-0.163em"> in the limit <img class="inline-scan" src="../scans/p0471/i020.png" alt="Original inline notation, page 446" width="244" height="44" style="width:2.843em;height:auto;vertical-align:0.023em"> leads to an expansion

[![Original typesetting on page 446, passage 7](../scans/p0471/b007.png)](../scans/p0471/b007.png)

<img class="inline-scan" src="../scans/p0471/i021.png" alt="Original inline notation, page 446" width="221" height="85" style="width:2.575em;height:auto;vertical-align:-0.256em"> as an infinite *power series* in <img class="inline-scan" src="../scans/p0471/i022.png" alt="Original inline notation, page 446" width="60" height="64" style="width:0.699em;height:auto;vertical-align:-0.012em">

The crucial problem, far transcending in difficulty that of the algebraic manipulations in Section <img class="inline-scan" src="../scans/p0471/i023.png" alt="Original inline notation, page 446" width="141" height="61" style="width:1.643em;height:auto;vertical-align:-0.012em"> is then to find estimates for the

<a id="page-472"></a>

## Page 447

[Original page](../../scans/p0472.png)

<img class="inline-scan" src="../scans/p0472/i001.png" alt="Original inline notation, page 447" width="489" height="79" style="width:5.697em;height:auto;vertical-align:-0.198em"> so that the accuracy of Taylor's representation by the

[![Original typesetting on page 447, passage 1](../../scans/p0472/b001.png)](../../scans/p0472/b001.png)

sense that at <img class="inline-scan" src="../../scans/p0472/i002.png" alt="Original inline notation, page 447" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.012em"> the functions <img class="inline-scan" src="../scans/p0472/i003.png" alt="Original inline notation, page 447" width="320" height="85" style="width:3.728em;height:auto;vertical-align:-0.268em"> as well as their derivatives

[![Original typesetting on page 447, passage 2](../../scans/p0472/b002.png)](../../scans/p0472/b002.png)

<img class="inline-scan" src="../../scans/p0472/i004.png" alt="Original inline notation, page 447" width="208" height="42" style="width:2.423em;height:auto;vertical-align:-0.023em"> together with its first <img class="inline-scan" src="../scans/p0472/i005.png" alt="Original inline notation, page 447" width="464" height="63" style="width:5.406em;height:auto;vertical-align:-0.023em">

### [![5.4 Expression and Estimates for the Remainder](../../scans/p0472/b003.png)](../../scans/p0472/b003.png) {#chapter-05-s4}

<img class="inline-scan" src="../../scans/p0472/i006.png" alt="Original inline notation, page 447" width="60" height="41" style="width:0.720em;height:auto;vertical-align:-0.036em"> *Cauchy's and Lagrange's Expressions*

[![Original typesetting on page 447, passage 4](../../scans/p0472/b004.png)](../../scans/p0472/b004.png)

A direct representation of the remainder <img class="inline-scan" src="../../scans/p0472/i007.png" alt="Original inline notation, page 447" width="115" height="75" style="width:1.340em;height:auto;vertical-align:-0.186em"> allowing estimates of its absolute value <img class="inline-scan" src="../../scans/p0472/i008.png" alt="Original inline notation, page 447" width="153" height="79" style="width:1.783em;height:auto;vertical-align:-0.210em"> is the core of Taylor's theorem. The results are easily obtained on the basis of the mean value theorem of calculus. They are moreover related to the *linear approximation of functions by*

[![Original typesetting on page 447, passage 5](../../scans/p0472/b005.png)](../../scans/p0472/b005.png)

Let us first examine again this approximation.

[![Original typesetting on page 447, passage 6](../../scans/p0472/b006.png)](../../scans/p0472/b006.png)

fact of order at least as small as <img class="inline-scan" src="../../scans/p0472/i009.png" alt="Original inline notation, page 447" width="62" height="76" style="width:0.722em;height:auto;vertical-align:-0.151em"> provided that not only <img class="inline-scan" src="../../scans/p0472/i010.png" alt="Original inline notation, page 447" width="79" height="80" style="width:0.920em;height:auto;vertical-align:-0.198em"> but also <img class="inline-scan" src="../../scans/p0472/i011.png" alt="Original inline notation, page 447" width="86" height="81" style="width:1.002em;height:auto;vertical-align:-0.221em"> exists and is continuous in our interval <img class="inline-scan" src="../../scans/p0472/i012.png" alt="Original inline notation, page 447" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.035em"> The estimate is obtained

[![Original typesetting on page 447, passage 7](../../scans/p0472/b007.png)](../../scans/p0472/b007.png)

and now consider <img class="inline-scan" src="../../scans/p0472/i013.png" alt="Original inline notation, page 447" width="39" height="62" style="width:0.454em;height:auto;vertical-align:-0.023em"> as fixed and the initial point <img class="inline-scan" src="../../scans/p0472/i014.png" alt="Original inline notation, page 447" width="42" height="42" style="width:0.489em;height:auto;vertical-align:-0.023em"> as variable; this equation defines <img class="inline-scan" src="../../scans/p0472/i015.png" alt="Original inline notation, page 447" width="58" height="59" style="width:0.676em;height:auto;vertical-align:-0.023em"> as a function of <img class="inline-scan" src="../../scans/p0472/i016.png" alt="Original inline notation, page 447" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.023em"> in the interval <img class="inline-scan" src="../../scans/p0472/i017.png" alt="Original inline notation, page 447" width="69" height="70" style="width:0.804em;height:auto;vertical-align:-0.151em"> then differentiation with respect to the variable <img class="inline-scan" src="../../scans/p0472/i018.png" alt="Original inline notation, page 447" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.012em"> yields zero on the left-hand side

[![Original typesetting on page 447, passage 8](../../scans/p0472/b008.png)](../../scans/p0472/b008.png)

and hence

[![Original typesetting on page 447, passage 9](../../scans/p0472/b009.png)](../../scans/p0472/b009.png)

<a id="page-473"></a>

## Page 448

[Original page](../../scans/p0473.png)

<img class="inline-scan" src="../scans/p0473/i001.png" alt="Original inline notation, page 448" width="441" height="88" style="width:5.138em;height:auto;vertical-align:-0.245em"> is bounded in an interval around <img class="inline-scan" src="../../scans/p0473/i002.png" alt="Original inline notation, page 448" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.163em"> we obtain finally an estimate that shows that the remainder or "error" <img class="inline-scan" src="../../scans/p0473/i003.png" alt="Original inline notation, page 448" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.245em"> is small of at least second order in <img class="inline-scan" src="../../scans/p0473/i004.png" alt="Original inline notation, page 448" width="69" height="61" style="width:0.804em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 448, passage 1](../../scans/p0473/b001.png)](../../scans/p0473/b001.png)

<img class="inline-scan" src="../scans/p0473/i005.png" alt="Original inline notation, page 448" width="301" height="63" style="width:3.507em;height:auto;vertical-align:0.000em"> from the special case <img class="inline-scan" src="../../scans/p0473/i006.png" alt="Original inline notation, page 448" width="199" height="60" style="width:2.318em;height:auto;vertical-align:0.000em"> to that of any order <img class="inline-scan" src="../scans/p0473/i007.png" alt="Original inline notation, page 448" width="263" height="64" style="width:3.064em;height:auto;vertical-align:-0.035em"> direct characterization of the remainder <img class="inline-scan" src="../../scans/p0473/i008.png" alt="Original inline notation, page 448" width="94" height="76" style="width:1.095em;height:auto;vertical-align:-0.221em"> is achieved by the same

[![Original typesetting on page 448, passage 2](../../scans/p0473/b002.png)](../../scans/p0473/b002.png)

<img class="inline-scan" src="../scans/p0473/i009.png" alt="Original inline notation, page 448" width="348" height="63" style="width:4.054em;height:auto;vertical-align:0.012em"> in which <img class="inline-scan" src="../../scans/p0473/i010.png" alt="Original inline notation, page 448" width="149" height="77" style="width:1.736em;height:auto;vertical-align:-0.186em"> is defined and has continuous derivatives up

[![Original typesetting on page 448, passage 3](../../scans/p0473/b003.png)](../../scans/p0473/b003.png)

the end point <img class="inline-scan" src="../../scans/p0473/i011.png" alt="Original inline notation, page 448" width="40" height="62" style="width:0.466em;height:auto;vertical-align:0.000em"> fixed. In formula <img class="inline-scan" src="../../scans/p0473/i012.png" alt="Original inline notation, page 448" width="416" height="86" style="width:4.847em;height:auto;vertical-align:-0.268em"> which defines <img class="inline-scan" src="../scans/p0473/i013.png" alt="Original inline notation, page 448" width="334" height="80" style="width:3.891em;height:auto;vertical-align:-0.210em"> <img class="inline-scan" src="../scans/p0473/i014.png" alt="Original printed text, page 448" width="692" height="63" style="width:8.062em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0473/i015.png" alt="Original printed text, page 448" width="734" height="85" style="width:8.551em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/p0473/i016.png" alt="Original printed text, page 448" width="547" height="85" style="width:6.373em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0473/i017.png" alt="Original printed text, page 448" width="444" height="63" style="width:5.173em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../../scans/p0473/i018.png" alt="Original inline notation, page 448" width="152" height="78" style="width:1.771em;height:auto;vertical-align:-0.186em"> is constant, we find from the product rule that almost all terms cancel out, and we are left with the formula.

[![Original typesetting on page 448, passage 4](../../scans/p0473/b004.png)](../../scans/p0473/b004.png)

for every value <img class="inline-scan" src="../../scans/p0473/i019.png" alt="Original inline notation, page 448" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.012em"> in the interval. Since for <img class="inline-scan" src="../../scans/p0473/i020.png" alt="Original inline notation, page 448" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.023em"> the remainder <img class="inline-scan" src="../scans/p0473/i021.png" alt="Original inline notation, page 448" width="178" height="79" style="width:2.074em;height:auto;vertical-align:-0.210em"> zero, this direct expression for its derivative as a function of <img class="inline-scan" src="../scans/p0473/i022.png" alt="Original inline notation, page 448" width="437" height="84" style="width:5.091em;height:auto;vertical-align:-0.280em">

[![Original typesetting on page 448, passage 5](../../scans/p0473/b005.png)](../../scans/p0473/b005.png)

This is an *exact integral representation of the remainder.*

<img class="inline-scan" src="../scans/p0473/i023.png" alt="Original printed text, page 448" width="439" height="63" style="width:5.115em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0473/i024.png" alt="Original printed text, page 448" width="518" height="80" style="width:6.035em;height:auto;vertical-align:-0.210em"> <img class="inline-scan" src="../scans/p0473/i025.png" alt="Original printed text, page 448" width="736" height="64" style="width:8.575em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0473/i026.png" alt="Original printed text, page 448" width="591" height="63" style="width:6.885em;height:auto;vertical-align:-0.023em"> follows directly by the mean value theorem of calculus applied to <img class="inline-scan" src="../scans/p0473/i027.png" alt="Original inline notation, page 448" width="165" height="78" style="width:1.922em;height:auto;vertical-align:-0.175em">

[![Original typesetting on page 448, passage 6](../../scans/p0473/b006.png)](../../scans/p0473/b006.png)

<img class="inline-scan" src="../scans/p0473/i028.png" alt="Original inline notation, page 448" width="273" height="72" style="width:3.181em;height:auto;vertical-align:-0.128em"> is a suitable, not specified, intermediate value between <img class="inline-scan" src="../scans/p0473/i029.png" alt="Original inline notation, page 448" width="278" height="64" style="width:3.239em;height:auto;vertical-align:0.000em"> The same estimate can also be obtained by applying to the expression <img class="inline-scan" src="../scans/p0473/i030.png" alt="Original inline notation, page 448" width="134" height="78" style="width:1.561em;height:auto;vertical-align:-0.198em"> the mean value theorem of integral calculus (Chapter <img class="inline-scan" src="../scans/p0473/i031.png" alt="Original inline notation, page 448" width="355" height="85" style="width:4.136em;height:auto;vertical-align:-0.245em">

[![Original typesetting on page 448, passage 7](../../scans/p0473/b007.png)](../../scans/p0473/b007.png)

<img class="inline-scan" src="../scans/p0473/i032.png" alt="Original inline notation, page 448" width="274" height="66" style="width:3.192em;height:auto;vertical-align:-0.035em"> is an unspecified quantity between <img class="inline-scan" src="../scans/p0473/i033.png" alt="Original inline notation, page 448" width="283" height="62" style="width:3.297em;height:auto;vertical-align:0.000em">

<a id="page-474"></a>

## Page 449

[Original page](../../scans/p0474.png)

We can also apply to the integral <img class="inline-scan" src="../scans/p0474/i001.png" alt="Original inline notation, page 449" width="394" height="79" style="width:4.681em;height:auto;vertical-align:-0.214em"> the *generalized mean* *value theorem* of integral calculus (see <img class="inline-scan" src="../scans/p0474/i002.png" alt="Original inline notation, page 449" width="248" height="86" style="width:2.947em;height:auto;vertical-align:-0.297em"> taking for the "weight

[![Original typesetting on page 449, passage 1](../../scans/p0474/b001.png)](../../scans/p0474/b001.png)

sign throughout the interval of <img class="inline-scan" src="../scans/p0474/i003.png" alt="Original inline notation, page 449" width="644" height="85" style="width:7.652em;height:auto;vertical-align:-0.273em">

[![Original typesetting on page 449, passage 2](../../scans/p0474/b002.png)](../../scans/p0474/b002.png)

yields *Lagrange's* form for the remainder

[![Original typesetting on page 449, passage 3](../../scans/p0474/b003.png)](../../scans/p0474/b003.png)

with a suitable quantity <img class="inline-scan" src="../scans/p0474/i004.png" alt="Original inline notation, page 449" width="835" height="85" style="width:9.921em;height:auto;vertical-align:-0.261em"> Lagrange's form is particularly suggestive, and hence more commonly applied, since it makes the remainder <img class="inline-scan" src="../scans/p0474/i005.png" alt="Original inline notation, page 449" width="95" height="75" style="width:1.129em;height:auto;vertical-align:-0.214em"> in the formula

[![Original typesetting on page 449, passage 4](../../scans/p0474/b004.png)](../../scans/p0474/b004.png)

look like the term <img class="inline-scan" src="../../scans/p0474/i006.png" alt="Original inline notation, page 449" width="765" height="90" style="width:9.089em;height:auto;vertical-align:-0.297em"> that would arise in the <img class="inline-scan" src="../scans/p0474/i007.png" alt="Original inline notation, page 449" width="510" height="83" style="width:6.059em;height:auto;vertical-align:-0.261em"> to one order higher, only with the argument <img class="inline-scan" src="../scans/p0474/i008.png" alt="Original inline notation, page 449" width="361" height="85" style="width:4.289em;height:auto;vertical-align:-0.261em">

[![Original typesetting on page 449, passage 5](../../scans/p0474/b005.png)](../../scans/p0474/b005.png)

<img class="inline-scan" src="../scans/p0474/i009.png" alt="Original printed text, page 449" width="727" height="78" style="width:8.638em;height:auto;vertical-align:-0.214em"> <img class="inline-scan" src="../scans/p0474/i010.png" alt="Original printed text, page 449" width="516" height="82" style="width:6.131em;height:auto;vertical-align:-0.226em"> <img class="inline-scan" src="../scans/p0474/i011.png" alt="Original printed text, page 449" width="1108" height="64" style="width:13.164em;height:auto;vertical-align:-0.036em"> containing the point <img class="inline-scan" src="../../scans/p0474/i012.png" alt="Original inline notation, page 449" width="60" height="54" style="width:0.713em;height:auto;vertical-align:-0.178em"> the quantity <img class="inline-scan" src="../../scans/p0474/i013.png" alt="Original inline notation, page 449" width="335" height="86" style="width:3.980em;height:auto;vertical-align:-0.273em"> has a fixed bound <img class="inline-scan" src="../../scans/p0474/i014.png" alt="Original inline notation, page 449" width="97" height="60" style="width:1.152em;height:auto;vertical-align:-0.012em"> Since then

[![Original typesetting on page 449, passage 6](../../scans/p0474/b006.png)](../../scans/p0474/b006.png)

the Taylor polynomial <img class="inline-scan" src="../../scans/p0474/i015.png" alt="Original inline notation, page 449" width="181" height="80" style="width:2.150em;height:auto;vertical-align:-0.226em"> gives for fixed <img class="inline-scan" src="../../scans/p0474/i016.png" alt="Original inline notation, page 449" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.024em"> an approximation to the

[![Original typesetting on page 449, passage 7](../../scans/p0474/b007.png)](../../scans/p0474/b007.png)

Our interest will be directed chiefly toward the question whether the <img class="inline-scan" src="../scans/p0474/i017.png" alt="Original inline notation, page 449" width="485" height="79" style="width:5.762em;height:auto;vertical-align:-0.214em"> tends to zero as <img class="inline-scan" src="../../scans/p0474/i018.png" alt="Original inline notation, page 449" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.012em"> increases; if this is the case, we say that we have expanded the function in an infinite Taylor series

[![Original typesetting on page 449, passage 8](../../scans/p0474/b008.png)](../../scans/p0474/b008.png)

<img class="inline-scan" src="../../scans/p0474/i019.png" alt="Original inline notation, page 449" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.279em"> The generalized mean value theorem was proved for the case of a positive <img class="inline-scan" src="../../scans/p0474/i020.png" alt="Original inline notation, page 449" width="136" height="72" style="width:1.898em;height:auto;vertical-align:-0.279em"> but it applies equally well when <img class="inline-scan" src="../../scans/p0474/i021.png" alt="Original inline notation, page 449" width="116" height="71" style="width:1.619em;height:auto;vertical-align:-0.279em"> is negative throughout the interval of integration.

<a id="page-475"></a>

## Page 450

[Original page](../../scans/p0475.png)

[![Original typesetting on page 450, passage 1](../../scans/p0475/b001.png)](../../scans/p0475/b001.png)

in particular, if we first put <img class="inline-scan" src="../../scans/p0475/i001.png" alt="Original inline notation, page 450" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.024em"> and then write <img class="inline-scan" src="../../scans/p0475/i002.png" alt="Original inline notation, page 450" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> in place of <img class="inline-scan" src="../scans/p0475/i003.png" alt="Original inline notation, page 450" width="187" height="75" style="width:2.244em;height:auto;vertical-align:-0.180em"> obtain the "power series"

[![Original typesetting on page 450, passage 2](../../scans/p0475/b002.png)](../../scans/p0475/b002.png)

We shall discuss examples in Section <img class="inline-scan" src="../../scans/p0475/i004.png" alt="Original inline notation, page 450" width="119" height="62" style="width:1.428em;height:auto;vertical-align:-0.036em">

For applications the finite Taylor expansion <img class="inline-scan" src="../../scans/p0475/i005.png" alt="Original inline notation, page 450" width="133" height="79" style="width:1.596em;height:auto;vertical-align:-0.216em"> for a fixed <img class="inline-scan" src="../../scans/p0475/i006.png" alt="Original inline notation, page 450" width="39" height="41" style="width:0.468em;height:auto;vertical-align:-0.012em"> with the remainder term is just as important. If we let <img class="inline-scan" src="../../scans/p0475/i007.png" alt="Original inline notation, page 450" width="39" height="62" style="width:0.468em;height:auto;vertical-align:-0.012em"> tend to zero in this formula in the terminology of Chapter <img class="inline-scan" src="../../scans/p0475/i008.png" alt="Original inline notation, page 450" width="329" height="83" style="width:3.948em;height:auto;vertical-align:-0.288em"> the various terms of the series tend to zero with different orders of magnitude in <img class="inline-scan" src="../scans/p0475/i009.png" alt="Original inline notation, page 450" width="263" height="63" style="width:3.156em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../../scans/p0475/i010.png" alt="Original inline notation, page 450" width="526" height="84" style="width:6.312em;height:auto;vertical-align:-0.264em"> represents the term of zero order in Taylor's series, the <img class="inline-scan" src="../scans/p0475/i011.png" alt="Original inline notation, page 450" width="596" height="87" style="width:7.152em;height:auto;vertical-align:-0.288em"> the term of first order, the expression <img class="inline-scan" src="../scans/p0475/i012.png" alt="Original inline notation, page 450" width="478" height="89" style="width:5.736em;height:auto;vertical-align:-0.288em"> term of second order, etc. We see from the form of the remainder that in <img class="inline-scan" src="../scans/p0475/i013.png" alt="Original inline notation, page 450" width="364" height="84" style="width:4.368em;height:auto;vertical-align:-0.288em"> a function as far as the term of <img class="inline-scan" src="../../scans/p0475/i014.png" alt="Original inline notation, page 450" width="113" height="62" style="width:1.356em;height:auto;vertical-align:-0.024em"> order we make an

[![Original typesetting on page 450, passage 3](../../scans/p0475/b003.png)](../../scans/p0475/b003.png)

in the cases of greatest interest the approximation in the immediate neighborhood of the point <img class="inline-scan" src="../../scans/p0475/i015.png" alt="Original inline notation, page 450" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.000em"> can be improved by increasing the value

[![Original typesetting on page 450, passage 4](../../scans/p0475/b004.png)](../../scans/p0475/b004.png)

<img class="inline-scan" src="../../scans/p0475/i016.png" alt="Original inline notation, page 450" width="60" height="61" style="width:0.766em;height:auto;vertical-align:0.000em"> *An Alternative Derivation of Taylor's Formula*

The integral representation <img class="inline-scan" src="../../scans/p0475/i017.png" alt="Original inline notation, page 450" width="133" height="80" style="width:1.596em;height:auto;vertical-align:-0.228em"> for the remainder term <img class="inline-scan" src="../../scans/p0475/i018.png" alt="Original inline notation, page 450" width="94" height="75" style="width:1.128em;height:auto;vertical-align:-0.204em"> in Taylor's theorem was based on formula <img class="inline-scan" src="../scans/p0475/i019.png" alt="Original inline notation, page 450" width="496" height="82" style="width:5.952em;height:auto;vertical-align:-0.216em"> Because of the importance of the theorem we give here a different version of the derivation, which leads directly to the expression for <img class="inline-scan" src="../../scans/p0475/i020.png" alt="Original inline notation, page 450" width="92" height="77" style="width:1.104em;height:auto;vertical-align:-0.228em"> by repeated *integration by parts* starting with the formula:

[![Original typesetting on page 450, passage 5](../../scans/p0475/b005.png)](../../scans/p0475/b005.png)

To transform <img class="inline-scan" src="../../scans/p0475/i021.png" alt="Original inline notation, page 450" width="135" height="81" style="width:1.620em;height:auto;vertical-align:-0.228em"> by successive integration by parts, we introduce

[![Original typesetting on page 450, passage 6](../../scans/p0475/b006.png)](../../scans/p0475/b006.png)

the functions

[![Original typesetting on page 450, passage 7](../../scans/p0475/b007.png)](../../scans/p0475/b007.png)

by the relations:

[![Original typesetting on page 450, passage 8](../../scans/p0475/b008.png)](../../scans/p0475/b008.png)

and the conditions

[![Original typesetting on page 450, passage 9](../../scans/p0475/b009.png)](../../scans/p0475/b009.png)

where we consider <img class="inline-scan" src="../../scans/p0475/i022.png" alt="Original inline notation, page 450" width="39" height="62" style="width:0.468em;height:auto;vertical-align:-0.012em"> as a fixed parameter. Clearly, the conditions <img class="inline-scan" src="../../scans/p0475/i023.png" alt="Original inline notation, page 450" width="136" height="78" style="width:1.632em;height:auto;vertical-align:-0.156em"> <img class="inline-scan" src="../scans/p0475/i024.png" alt="Original inline notation, page 450" width="302" height="79" style="width:3.624em;height:auto;vertical-align:-0.204em"> determine successively all <img class="inline-scan" src="../../scans/p0475/i025.png" alt="Original inline notation, page 450" width="176" height="85" style="width:2.112em;height:auto;vertical-align:-0.240em"> As is verified immediately

<a id="page-476"></a>

## Page 451

[Original page](../../scans/p0476.png)

<img class="inline-scan" src="../scans/p0476/i001.png" alt="Original inline notation, page 451" width="298" height="86" style="width:3.472em;height:auto;vertical-align:-0.233em"> are just the polynomials

[![Original typesetting on page 451, passage 1](../../scans/p0476/b001.png)](../../scans/p0476/b001.png)

We note in passing that the functions <img class="inline-scan" src="../../scans/p0476/i002.png" alt="Original inline notation, page 451" width="66" height="73" style="width:0.843em;height:auto;vertical-align:-0.255em"> originate from each other by successive integration, leaving constants of integration open; therefore the defining conditions <img class="inline-scan" src="../../scans/p0476/i003.png" alt="Original inline notation, page 451" width="124" height="70" style="width:1.583em;height:auto;vertical-align:-0.191em"> could also be satisfied by functions satisfying other

[![Original typesetting on page 451, passage 2](../../scans/p0476/b002.png)](../../scans/p0476/b002.png)

integrating the last term again by parts, we find

[![Original typesetting on page 451, passage 3](../../scans/p0476/b003.png)](../../scans/p0476/b003.png)

and repeating the process <img class="inline-scan" src="../scans/p0476/i004.png" alt="Original inline notation, page 451" width="275" height="75" style="width:3.204em;height:auto;vertical-align:-0.163em">

[![Original typesetting on page 451, passage 4](../../scans/p0476/b004.png)](../../scans/p0476/b004.png)

where, by the definition of <img class="inline-scan" src="../../scans/p0476/i005.png" alt="Original inline notation, page 451" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.210em">

[![Original typesetting on page 451, passage 5](../../scans/p0476/b005.png)](../../scans/p0476/b005.png)

Thus we have again proved

[![Original typesetting on page 451, passage 6](../../scans/p0476/b006.png)](../../scans/p0476/b006.png)

<a id="page-477"></a>

## Page 452

[Original page](../../scans/p0477.png)

*with the remainder* <img class="inline-scan" src="../scans/p0477/i001.png" alt="Original inline notation, page 452" width="114" height="74" style="width:1.396em;height:auto;vertical-align:-0.220em"> *depending on* <img class="inline-scan" src="../scans/p0477/i002.png" alt="Original inline notation, page 452" width="387" height="75" style="width:4.739em;height:auto;vertical-align:-0.171em"> *given by the expression*

[![Original typesetting on page 452, passage 1](../../scans/p0477/b001.png)](../../scans/p0477/b001.png)

By changes of notation we obtain slightly different expressions of the

[![Original typesetting on page 452, passage 2](../../scans/p0477/b002.png)](../../scans/p0477/b002.png)

<img class="inline-scan" src="../scans/p0477/i003.png" alt="Original printed text, page 452" width="697" height="63" style="width:8.364em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0477/i004.png" alt="Original printed text, page 452" width="545" height="84" style="width:6.540em;height:auto;vertical-align:-0.264em"> <img class="inline-scan" src="../scans/p0477/i005.png" alt="Original printed text, page 452" width="560" height="76" style="width:6.720em;height:auto;vertical-align:-0.156em">

[![Original typesetting on page 452, passage 3](../../scans/p0477/b003.png)](../../scans/p0477/b003.png)

with the remainder

[![Original typesetting on page 452, passage 4](../../scans/p0477/b004.png)](../../scans/p0477/b004.png)

Applying the mean value theorem of integral calculus or its generalized form to the integral leads to the Cauchy formula

[![Original typesetting on page 452, passage 5](../../scans/p0477/b005.png)](../../scans/p0477/b005.png)

and respectively, the Lagrange formula

[![Original typesetting on page 452, passage 6](../../scans/p0477/b006.png)](../../scans/p0477/b006.png)

for the remainder, as was shown before <img class="inline-scan" src="../scans/p0477/i006.png" alt="Original inline notation, page 452" width="589" height="84" style="width:7.068em;height:auto;vertical-align:-0.276em"> is a suitable nonspecified number with <img class="inline-scan" src="../scans/p0477/i007.png" alt="Original inline notation, page 452" width="366" height="75" style="width:4.392em;height:auto;vertical-align:-0.180em"> (not the same in both formulas).

[![Original typesetting on page 452, passage 7](../../scans/p0477/b007.png)](../../scans/p0477/b007.png)

<img class="inline-scan" src="../../scans/p0477/i008.png" alt="Original inline notation, page 452" width="18" height="30" style="width:0.257em;height:auto;vertical-align:0.271em"> This special case of the theorem is sometimes without historical justification, called Maclaurin's theorem. Taylor's general theorem was published in <img class="inline-scan" src="../../scans/p0477/i009.png" alt="Original inline notation, page 452" width="157" height="61" style="width:2.243em;height:auto;vertical-align:-0.171em"> Maclaurin's special result, in <img class="inline-scan" src="../../scans/p0477/i010.png" alt="Original inline notation, page 452" width="148" height="50" style="width:2.114em;height:auto;vertical-align:0.000em">

<a id="page-478"></a>

## Page 453

[Original page](../../scans/p0478.png)

[![Original typesetting on page 453, passage 1](../../scans/p0478/b001.png)](../../scans/p0478/b001.png)

As an exercise, the reader should construct functions <img class="inline-scan" src="../scans/p0478/i001.png" alt="Original inline notation, page 453" width="440" height="87" style="width:5.126em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../../scans/p0478/i002.png" alt="Original inline notation, page 453" width="133" height="77" style="width:1.550em;height:auto;vertical-align:-0.210em"> for which the side conditions <img class="inline-scan" src="../../scans/p0478/i003.png" alt="Original inline notation, page 453" width="134" height="78" style="width:1.561em;height:auto;vertical-align:-0.198em"> are replaced by the relations

[![Original typesetting on page 453, passage 2](../../scans/p0478/b002.png)](../../scans/p0478/b002.png)

<img class="inline-scan" src="../scans/p0478/i004.png" alt="Original inline notation, page 453" width="326" height="77" style="width:3.798em;height:auto;vertical-align:-0.175em"> (see Chapter <img class="inline-scan" src="../../scans/p0478/i005.png" alt="Original inline notation, page 453" width="56" height="73" style="width:0.652em;height:auto;vertical-align:-0.140em"> Appendix A).

### 5.5 Expansions of the Elementary Functions {#chapter-05-s5}

The preceding general results permit us to expand the simple elementary functions in Taylor series. Expansions of other functions will be <img class="inline-scan" src="../scans/p0478/i006.png" alt="Original printed text, page 453" width="820" height="84" style="width:9.553em;height:auto;vertical-align:-0.268em">

<img class="inline-scan" src="../scans/p0478/i007.png" alt="Original printed text, page 453" width="1001" height="78" style="width:12.384em;height:auto;vertical-align:-0.223em">

First we expand the exponential function, <img class="inline-scan" src="../../scans/p0478/i008.png" alt="Original inline notation, page 453" width="361" height="77" style="width:4.206em;height:auto;vertical-align:-0.210em"> In this case all the derivatives are identical with <img class="inline-scan" src="../../scans/p0478/i009.png" alt="Original inline notation, page 453" width="151" height="84" style="width:1.759em;height:auto;vertical-align:-0.256em"> and have the value <img class="inline-scan" src="../scans/p0478/i010.png" alt="Original inline notation, page 453" width="181" height="61" style="width:2.109em;height:auto;vertical-align:-0.023em">

[![Original typesetting on page 453, passage 3](../../scans/p0478/b003.png)](../../scans/p0478/b003.png)

yields at once the formula:

[![Original typesetting on page 453, passage 4](../../scans/p0478/b004.png)](../../scans/p0478/b004.png)

If we now let <img class="inline-scan" src="../../scans/p0478/i011.png" alt="Original inline notation, page 453" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.012em"> increase beyond all bounds, the remainder <img class="inline-scan" src="../scans/p0478/i012.png" alt="Original inline notation, page 453" width="312" height="80" style="width:3.635em;height:auto;vertical-align:-0.221em">

[![Original typesetting on page 453, passage 5](../../scans/p0478/b005.png)](../../scans/p0478/b005.png)

<img class="inline-scan" src="../scans/p0478/i013.png" alt="Original printed text, page 453" width="515" height="85" style="width:6.000em;height:auto;vertical-align:-0.233em"> <img class="inline-scan" src="../scans/p0478/i014.png" alt="Original printed text, page 453" width="589" height="77" style="width:6.862em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../scans/p0478/i015.png" alt="Original printed text, page 453" width="1035" height="82" style="width:12.058em;height:auto;vertical-align:-0.198em">

[![Original typesetting on page 453, passage 6](../../scans/p0478/b006.png)](../../scans/p0478/b006.png)

so that

[![Original typesetting on page 453, passage 7](../../scans/p0478/b007.png)](../../scans/p0478/b007.png)

Since the first two factors on the right are independent of <img class="inline-scan" src="../scans/p0478/i016.png" alt="Original inline notation, page 453" width="376" height="73" style="width:4.381em;height:auto;vertical-align:-0.151em"> <img class="inline-scan" src="../../scans/p0478/i017.png" alt="Original inline notation, page 453" width="708" height="83" style="width:8.249em;height:auto;vertical-align:-0.151em"> our statement is proved.

<a id="page-479"></a>

## Page 454

[Original page](../../scans/p0479.png)

The function <img class="inline-scan" src="../../scans/p0479/i001.png" alt="Original inline notation, page 454" width="65" height="56" style="width:0.757em;height:auto;vertical-align:0.023em"> therefore is represented by the infinite series

[![Original typesetting on page 454, passage 1](../../scans/p0479/b001.png)](../../scans/p0479/b001.png)

This expansion is *valid for all values of* <img class="inline-scan" src="../../scans/p0479/i002.png" alt="Original inline notation, page 454" width="58" height="43" style="width:0.680em;height:auto;vertical-align:-0.047em"> In particular, for <img class="inline-scan" src="../scans/p0479/i003.png" alt="Original inline notation, page 454" width="338" height="61" style="width:3.965em;height:auto;vertical-align:-0.035em"> obtain again the infinite series that served to define the number <img class="inline-scan" src="../scans/p0479/i004.png" alt="Original inline notation, page 454" width="141" height="64" style="width:1.643em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 454, passage 2](../../scans/p0479/b002.png)](../../scans/p0479/b002.png)

Of course, for numerical calculations we must make use of the form of Taylor's theorem with the remainder; for <img class="inline-scan" src="../scans/p0479/i005.png" alt="Original inline notation, page 454" width="398" height="74" style="width:4.637em;height:auto;vertical-align:-0.151em"> example, (compare with similar computation on <img class="inline-scan" src="../scans/p0479/i006.png" alt="Original inline notation, page 454" width="219" height="86" style="width:2.551em;height:auto;vertical-align:-0.303em"> we have

[![Original typesetting on page 454, passage 3](../../scans/p0479/b003.png)](../../scans/p0479/b003.png)

If we wish to calculate <img class="inline-scan" src="../../scans/p0479/i007.png" alt="Original inline notation, page 454" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.023em"> with an error of at most <img class="inline-scan" src="../../scans/p0479/i008.png" alt="Original inline notation, page 454" width="307" height="82" style="width:3.577em;height:auto;vertical-align:-0.221em"> we need only <img class="inline-scan" src="../scans/p0479/i009.png" alt="Original inline notation, page 454" width="314" height="61" style="width:3.658em;height:auto;vertical-align:0.000em"> so large that the remainder is less than <img class="inline-scan" src="../../scans/p0479/i010.png" alt="Original inline notation, page 454" width="307" height="82" style="width:3.577em;height:auto;vertical-align:-0.221em"> and since

[![Original typesetting on page 454, passage 4](../../scans/p0479/b004.png)](../../scans/p0479/b004.png)

<img class="inline-scan" src="../../scans/p0479/i011.png" alt="Original inline notation, page 454" width="451" height="73" style="width:5.254em;height:auto;vertical-align:-0.151em"> with an error less than <img class="inline-scan" src="../../scans/p0479/i012.png" alt="Original inline notation, page 454" width="244" height="61" style="width:2.843em;height:auto;vertical-align:-0.023em">

[![Original typesetting on page 454, passage 5](../../scans/p0479/b005.png)](../../scans/p0479/b005.png)

For the functions <img class="inline-scan" src="../../scans/p0479/i013.png" alt="Original inline notation, page 454" width="941" height="75" style="width:10.963em;height:auto;vertical-align:-0.175em"> we find the following

[![Original typesetting on page 454, passage 6](../../scans/p0479/b006.png)](../../scans/p0479/b006.png)

Thus in the approximating polynomials in <img class="inline-scan" src="../scans/p0479/i014.png" alt="Original inline notation, page 454" width="903" height="75" style="width:10.520em;height:auto;vertical-align:-0.140em"> coefficients of the even powers of <img class="inline-scan" src="../../scans/p0479/i015.png" alt="Original inline notation, page 454" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.023em"> will vanish, whereas in those <img class="inline-scan" src="../scans/p0479/i016.png" alt="Original inline notation, page 454" width="714" height="63" style="width:8.318em;height:auto;vertical-align:-0.023em"> the coefficients of the odd powers vanish.

[![Original typesetting on page 454, passage 7](../../scans/p0479/b007.png)](../../scans/p0479/b007.png)

series for <img class="inline-scan" src="../scans/p0479/i017.png" alt="Original inline notation, page 454" width="53" height="47" style="width:0.740em;height:auto;vertical-align:-0.167em"> for it is always true that <img class="inline-scan" src="../scans/p0479/i018.png" alt="Original inline notation, page 454" width="414" height="65" style="width:5.777em;height:auto;vertical-align:-0.181em"> and therefore

[![Original typesetting on page 454, passage 8](../../scans/p0479/b008.png)](../../scans/p0479/b008.png)

<a id="page-480"></a>

## Page 455

[Original page](../../scans/p0480.png)

[![Original typesetting on page 455, passage 1](../../scans/p0480/b001.png)](../../scans/p0480/b001.png)

When we use Lagrange's form of the remainder <img class="inline-scan" src="../../scans/p0480/i001.png" alt="Original inline notation, page 455" width="395" height="87" style="width:4.740em;height:auto;vertical-align:-0.300em"> the Taylor series for our functions take the form:

[![Original typesetting on page 455, passage 2](../../scans/p0480/b002.png)](../../scans/p0480/b002.png)

where, of course, in each of the four formulas <img class="inline-scan" src="../../scans/p0480/i002.png" alt="Original inline notation, page 455" width="35" height="64" style="width:0.420em;height:auto;vertical-align:-0.024em"> denotes a different number in the interval <img class="inline-scan" src="../../scans/p0480/i003.png" alt="Original inline notation, page 455" width="394" height="78" style="width:4.728em;height:auto;vertical-align:-0.180em"> a number which in addition depends <img class="inline-scan" src="../scans/p0480/i004.png" alt="Original inline notation, page 455" width="150" height="43" style="width:1.800em;height:auto;vertical-align:-0.012em"> and on <img class="inline-scan" src="../../scans/p0480/i005.png" alt="Original inline notation, page 455" width="60" height="42" style="width:0.720em;height:auto;vertical-align:-0.012em"> Since in each of these formulas, the remainder tends to zero as <img class="inline-scan" src="../../scans/p0480/i006.png" alt="Original inline notation, page 455" width="40" height="41" style="width:0.480em;height:auto;vertical-align:0.000em"> increases, as can be seen by exactly the same argument as in the case of <img class="inline-scan" src="../../scans/p0480/i007.png" alt="Original inline notation, page 455" width="83" height="71" style="width:0.996em;height:auto;vertical-align:-0.156em"> we can make the approximations as precise as we wish. We thus obtain the four infinite series, valid for all values <img class="inline-scan" src="../../scans/p0480/i008.png" alt="Original inline notation, page 455" width="69" height="42" style="width:0.828em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 455, passage 3](../../scans/p0480/b003.png)](../../scans/p0480/b003.png)

accordance with the definitions of the hyperbolic functions (see <img class="inline-scan" src="../scans/p0480/i009.png" alt="Original inline notation, page 455" width="262" height="85" style="width:3.144em;height:auto;vertical-align:-0.264em">

<a id="page-481"></a>

## Page 456

[Original page](../../scans/p0481.png)

<img class="inline-scan" src="../scans/p0481/i001.png" alt="Original printed text, page 456" width="803" height="64" style="width:9.733em;height:auto;vertical-align:-0.048em">

We pass over the Taylor series for the functions <img class="inline-scan" src="../../scans/p0481/i002.png" alt="Original inline notation, page 456" width="389" height="86" style="width:4.668em;height:auto;vertical-align:-0.276em"> and are <img class="inline-scan" src="../../scans/p0481/i003.png" alt="Original inline notation, page 456" width="173" height="53" style="width:2.076em;height:auto;vertical-align:-0.036em"> already treated directly in Section <img class="inline-scan" src="../../scans/p0481/i004.png" alt="Original inline notation, page 456" width="118" height="61" style="width:1.416em;height:auto;vertical-align:-0.012em"> We shall, however, take up the generalization of the binomial theorem for arbitrary exponents,

[![Original typesetting on page 456, passage 1](../../scans/p0481/b001.png)](../../scans/p0481/b001.png)

<img class="inline-scan" src="../scans/p0481/i005.png" alt="Original printed text, page 456" width="443" height="63" style="width:5.316em;height:auto;vertical-align:-0.048em"> <img class="inline-scan" src="../scans/p0481/i006.png" alt="Original printed text, page 456" width="431" height="61" style="width:5.172em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0481/i007.png" alt="Original printed text, page 456" width="500" height="84" style="width:6.000em;height:auto;vertical-align:-0.276em"> <img class="inline-scan" src="../scans/p0481/i008.png" alt="Original printed text, page 456" width="538" height="63" style="width:6.456em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0481/i009.png" alt="Original printed text, page 456" width="458" height="63" style="width:5.496em;height:auto;vertical-align:-0.036em"> atives are continuous, except in the trivial case of nonnegative integral values of <img class="inline-scan" src="../../scans/p0481/i010.png" alt="Original inline notation, page 456" width="60" height="40" style="width:0.720em;height:auto;vertical-align:-0.048em"> We first calculate the derivatives of <img class="inline-scan" src="../scans/p0481/i011.png" alt="Original inline notation, page 456" width="536" height="85" style="width:6.432em;height:auto;vertical-align:-0.288em">

[![Original typesetting on page 456, passage 2](../../scans/p0481/b002.png)](../../scans/p0481/b002.png)

In particular, for <img class="inline-scan" src="../../scans/p0481/i012.png" alt="Original inline notation, page 456" width="209" height="60" style="width:2.508em;height:auto;vertical-align:0.000em"> we have

[![Original typesetting on page 456, passage 3](../../scans/p0481/b003.png)](../../scans/p0481/b003.png)

Taylor's theorem then states

[![Original typesetting on page 456, passage 4](../../scans/p0481/b004.png)](../../scans/p0481/b004.png)

*Convergence*

We must yet discuss the remainder. This problem is not very difficult, but nonetheless is not quite so simple as the cases previously treated. We shall obtain an estimate for the remainder both directly and also as a special case of a general result of Section <img class="inline-scan" src="../../scans/p0481/i013.png" alt="Original inline notation, page 456" width="146" height="63" style="width:1.752em;height:auto;vertical-align:-0.024em"> This will <img class="inline-scan" src="../scans/p0481/i014.png" alt="Original printed text, page 456" width="442" height="82" style="width:5.304em;height:auto;vertical-align:-0.228em"> <img class="inline-scan" src="../scans/p0481/i015.png" alt="Original printed text, page 456" width="478" height="62" style="width:5.736em;height:auto;vertical-align:0.012em"> <img class="inline-scan" src="../scans/p0481/i016.png" alt="Original printed text, page 456" width="763" height="76" style="width:9.156em;height:auto;vertical-align:-0.156em"> <img class="inline-scan" src="../scans/p0481/i017.png" alt="Original printed text, page 456" width="741" height="79" style="width:8.892em;height:auto;vertical-align:-0.204em">

[![Original typesetting on page 456, passage 5](../../scans/p0481/b005.png)](../../scans/p0481/b005.png)

be expanded in the infinite binomial series

[![Original typesetting on page 456, passage 6](../../scans/p0481/b006.png)](../../scans/p0481/b006.png)

<a id="page-482"></a>

## Page 457

[Original page](../../scans/p0482.png)

where for brevity we have introduced the general binomial coefficients

[![Original typesetting on page 457, passage 1](../../scans/p0482/b001.png)](../../scans/p0482/b001.png)

We only have to factor out <img class="inline-scan" src="../scans/p0482/i001.png" alt="Original inline notation, page 457" width="71" height="60" style="width:0.852em;height:auto;vertical-align:-0.036em"> and apply the binomial expansion with

[![Original typesetting on page 457, passage 2](../../scans/p0482/b002.png)](../../scans/p0482/b002.png)

### 5.6 Geometrical Applications {#chapter-05-s6}

The behavior of a function <img class="inline-scan" src="../../scans/p0482/i002.png" alt="Original inline notation, page 457" width="149" height="78" style="width:1.788em;height:auto;vertical-align:-0.216em"> in a neighborhood of the point <img class="inline-scan" src="../scans/p0482/i003.png" alt="Original printed text, page 457" width="479" height="73" style="width:5.748em;height:auto;vertical-align:-0.144em"> <img class="inline-scan" src="../scans/p0482/i004.png" alt="Original printed text, page 457" width="699" height="83" style="width:8.388em;height:auto;vertical-align:-0.264em"> <img class="inline-scan" src="../scans/p0482/i005.png" alt="Original printed text, page 457" width="887" height="85" style="width:10.644em;height:auto;vertical-align:-0.264em"> <img class="inline-scan" src="../scans/p0482/i006.png" alt="Original printed text, page 457" width="343" height="62" style="width:4.116em;height:auto;vertical-align:-0.012em">

<a id="page-483"></a>

## Page 458

[Original page](../../scans/p0483.png)

its points, can be described in detail by means of Taylor's theorem, since this theorem permits us to resolve the increment of the function

[![Original typesetting on page 458, passage 1](../../scans/p0483/b001.png)](../../scans/p0483/b001.png)

of the first order, second order, etc., in <img class="inline-scan" src="../../scans/p0483/i001.png" alt="Original inline notation, page 458" width="60" height="65" style="width:0.713em;height:auto;vertical-align:-0.024em">

<img class="inline-scan" src="../scans/p0483/i002.png" alt="Original printed text, page 458" width="737" height="77" style="width:8.844em;height:auto;vertical-align:-0.216em">

[![Original typesetting on page 458, passage 2](../../scans/p0483/b002.png)](../../scans/p0483/b002.png)

*Contact of Higher Order*

[![Original typesetting on page 458, passage 3](../../scans/p0483/b003.png)](../../scans/p0483/b003.png)

If at a point <img class="inline-scan" src="../../scans/p0483/i003.png" alt="Original inline notation, page 458" width="229" height="56" style="width:2.721em;height:auto;vertical-align:-0.166em"> two curves <img class="inline-scan" src="../scans/p0483/i004.png" alt="Original inline notation, page 458" width="792" height="86" style="width:9.410em;height:auto;vertical-align:-0.261em"> intersect and have a common tangent, we say that the curves touch one another or have contact of the first order. In this case the Taylor expansions of the

[![Original typesetting on page 458, passage 4](../../scans/p0483/b004.png)](../../scans/p0483/b004.png)

first order in <img class="inline-scan" src="../../scans/p0483/i005.png" alt="Original inline notation, page 458" width="59" height="65" style="width:0.701em;height:auto;vertical-align:-0.036em"> If, in addition, at the point <img class="inline-scan" src="../../scans/p0483/i006.png" alt="Original inline notation, page 458" width="208" height="42" style="width:2.471em;height:auto;vertical-align:-0.012em"> the second derivatives <img class="inline-scan" src="../scans/p0483/i007.png" alt="Original inline notation, page 458" width="574" height="85" style="width:6.820em;height:auto;vertical-align:-0.297em"> are also equal to each other, we say that the curves have contact of the second order. Then the terms of second order in the Taylor expansions <img class="inline-scan" src="../scans/p0483/i008.png" alt="Original inline notation, page 458" width="351" height="84" style="width:4.170em;height:auto;vertical-align:-0.273em"> will also agree. If we assume that both functions have continuous derivatives of at least the third order, then the difference

[![Original typesetting on page 458, passage 5](../../scans/p0483/b005.png)](../../scans/p0483/b005.png)

can be expressed in the form

[![Original typesetting on page 458, passage 6](../../scans/p0483/b006.png)](../../scans/p0483/b006.png)

We can proceed in this way and consider the general case where the Taylor series for <img class="inline-scan" src="../scans/p0483/i009.png" alt="Original inline notation, page 458" width="498" height="85" style="width:5.917em;height:auto;vertical-align:-0.261em"> agree up to terms of the <img class="inline-scan" src="../scans/p0483/i010.png" alt="Original inline notation, page 458" width="372" height="75" style="width:4.420em;height:auto;vertical-align:-0.143em"> that is,

[![Original typesetting on page 458, passage 7](../../scans/p0483/b007.png)](../../scans/p0483/b007.png)

conditions the curves defined by our two functions are said to have contact of the <img class="inline-scan" src="../../scans/p0483/i011.png" alt="Original inline notation, page 458" width="114" height="62" style="width:1.354em;height:auto;vertical-align:0.000em"> order at the point <img class="inline-scan" src="../../scans/p0483/i012.png" alt="Original inline notation, page 458" width="227" height="46" style="width:2.697em;height:auto;vertical-align:0.000em"> The difference of the two functions is then of the form

[![Original typesetting on page 458, passage 8](../../scans/p0483/b008.png)](../../scans/p0483/b008.png)

<a id="page-484"></a>

## Page 459

[Original page](../../scans/p0484.png)

where since <img class="inline-scan" src="../../scans/p0484/i001.png" alt="Original inline notation, page 459" width="367" height="76" style="width:4.276em;height:auto;vertical-align:-0.198em"> the quantity <img class="inline-scan" src="../../scans/p0484/i002.png" alt="Original inline notation, page 459" width="793" height="82" style="width:9.239em;height:auto;vertical-align:-0.233em"> tends to

[![Original typesetting on page 459, passage 1, including Figure 5.1](../../scans/p0484/b001.png)](../../scans/p0484/b001.png)

The Taylor polynomials defined by

[![Original typesetting on page 459, passage 2](../../scans/p0484/b002.png)](../../scans/p0484/b002.png)

are characterized geometrically as the "parabolas" of the <img class="inline-scan" src="../scans/p0484/i003.png" alt="Original inline notation, page 459" width="345" height="64" style="width:4.019em;height:auto;vertical-align:-0.012em"> having contact of the greatest possible order with the graph of the given function at the given point. Hence these parabolas are sometimes called *osculating parabolas.* (Only for <img class="inline-scan" src="../../scans/p0484/i004.png" alt="Original inline notation, page 459" width="207" height="60" style="width:2.412em;height:auto;vertical-align:0.012em"> are these curves <img class="inline-scan" src="../scans/p0484/i005.png" alt="Original inline notation, page 459" width="273" height="85" style="width:3.181em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../scans/p0484/i006.png" alt="Original inline notation, page 459" width="182" height="62" style="width:2.120em;height:auto;vertical-align:0.000em"> in the ordinary sense.)

[![Original typesetting on page 459, passage 3](../../scans/p0484/b003.png)](../../scans/p0484/b003.png)

<img class="inline-scan" src="../scans/p0484/i007.png" alt="Original printed text, page 459" width="441" height="84" style="width:5.138em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../scans/p0484/i008.png" alt="Original printed text, page 459" width="574" height="85" style="width:6.687em;height:auto;vertical-align:-0.268em">

<a id="page-485"></a>

## Page 460

[Original page](../../scans/p0485.png)

[![Original typesetting on page 460, passage 1](../../scans/p0485/b001.png)](../../scans/p0485/b001.png)

order at a point <img class="inline-scan" src="../../scans/p0485/i001.png" alt="Original inline notation, page 460" width="229" height="55" style="width:2.721em;height:auto;vertical-align:-0.154em"> might possibly have contact of an even higher

[![Original typesetting on page 460, passage 2](../../scans/p0485/b002.png)](../../scans/p0485/b002.png)

If this is not the case, that is, if <img class="inline-scan" src="../../scans/p0485/i002.png" alt="Original inline notation, page 460" width="736" height="87" style="width:8.745em;height:auto;vertical-align:-0.321em"> we say that the order of contact is exactly <img class="inline-scan" src="../../scans/p0485/i003.png" alt="Original inline notation, page 460" width="88" height="63" style="width:1.046em;height:auto;vertical-align:-0.012em">

*Contact of Even or Odd Order*

From our formulas as well as from intuition we can state a remarkable fact often unnoticed by beginners. Let the contact of two curves be exactly of even order; that is, an even number <img class="inline-scan" src="../../scans/p0485/i004.png" alt="Original inline notation, page 460" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.024em"> of derivatives of the two functions have the same value at the point in question, whereas the

[![Original typesetting on page 460, passage 3](../../scans/p0485/b003.png)](../../scans/p0485/b003.png)

values of <img class="inline-scan" src="../../scans/p0485/i005.png" alt="Original inline notation, page 460" width="38" height="62" style="width:0.451em;height:auto;vertical-align:0.000em"> and for numerically small negative values of <img class="inline-scan" src="../../scans/p0485/i006.png" alt="Original inline notation, page 460" width="58" height="63" style="width:0.689em;height:auto;vertical-align:-0.012em"> The two curves then *cross* at the point of contact. This occurs, for instance, in contact of the second order if the third derivatives have different values. In contrast, contact exactly of an odd order, for example, an

[![Original typesetting on page 460, passage 4](../../scans/p0485/b004.png)](../../scans/p0485/b004.png)

positive or negative; the two curves therefore do not cross in a neighborhood of the point of contact. The simplest example is the contact of a curve with its tangent. The tangent can cross the curve only at points where the contact is at least of second order; it does actually cross the curve at points where the order of contact is even, for example,

[![Original typesetting on page 460, passage 5](../../scans/p0485/b005.png)](../../scans/p0485/b005.png)

points where the order of contact is odd the tangent does not cross the curve, as for example, at an ordinary point of the curve where the second derivative is not zero, such as for the curve <img class="inline-scan" src="../../scans/p0485/i007.png" alt="Original inline notation, page 460" width="234" height="77" style="width:2.780em;height:auto;vertical-align:-0.178em"> at the

[![Original typesetting on page 460, passage 6](../../scans/p0485/b006.png)](../../scans/p0485/b006.png)

We know from Chapter <img class="inline-scan" src="../../scans/p0485/i008.png" alt="Original inline notation, page 460" width="331" height="82" style="width:3.933em;height:auto;vertical-align:-0.273em"> that for the circle of curvature at

[![Original typesetting on page 460, passage 7](../../scans/p0485/b007.png)](../../scans/p0485/b007.png)

<img class="inline-scan" src="../scans/p0485/i009.png" alt="Original printed text, page 460" width="777" height="89" style="width:9.232em;height:auto;vertical-align:-0.321em"> <img class="inline-scan" src="../scans/p0485/i010.png" alt="Original printed text, page 460" width="446" height="63" style="width:5.299em;height:auto;vertical-align:-0.048em"> <img class="inline-scan" src="../scans/p0485/i011.png" alt="Original printed text, page 460" width="421" height="63" style="width:5.002em;height:auto;vertical-align:-0.048em"> <img class="inline-scan" src="../scans/p0485/i012.png" alt="Original printed text, page 460" width="751" height="63" style="width:8.923em;height:auto;vertical-align:-0.048em"> osculating circle at the point of the curve under discussion; that is, it is the circle which at that point has contact of the second order with the curve. In the limiting case of a point of inflection, or in general, of a point at which the curvature is zero and the radius of curvature is infinite, the circle of curvature degenerates into the tangent. In ordinary

[![Original typesetting on page 460, passage 8](../../scans/p0485/b008.png)](../../scans/p0485/b008.png)

<img class="inline-scan" src="../../scans/p0485/i013.png" alt="Original inline notation, page 460" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.245em"> That the order of contact of two curves is a genuine geometrical relation which is unaffected by change of axes is a <img class="inline-scan" src="../../scans/p0485/i014.png" alt="Original inline notation, page 460" width="109" height="53" style="width:1.486em;height:auto;vertical-align:0.000em"> which can be easily confirmed by means of the formulas for change of axes (see Chapter <img class="inline-scan" src="../../scans/p0485/i015.png" alt="Original inline notation, page 460" width="298" height="72" style="width:4.064em;height:auto;vertical-align:-0.286em">

<a id="page-486"></a>

## Page 461

[Original page](../../scans/p0486.png)

cases, when the contact at the point in question is not of an order <img class="inline-scan" src="../scans/p0486/i001.png" alt="Original printed text, page 461" width="409" height="84" style="width:5.060em;height:auto;vertical-align:-0.309em"> <img class="inline-scan" src="../scans/p0486/i002.png" alt="Original printed text, page 461" width="538" height="74" style="width:6.656em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../scans/p0486/i003.png" alt="Original printed text, page 461" width="649" height="64" style="width:8.029em;height:auto;vertical-align:-0.037em"> <img class="inline-scan" src="../scans/p0486/i004.png" alt="Original printed text, page 461" width="810" height="85" style="width:10.021em;height:auto;vertical-align:-0.297em"> the curve, but also crosses it <img class="inline-scan" src="../scans/p0486/i005.png" alt="Original inline notation, page 461" width="766" height="85" style="width:9.476em;height:auto;vertical-align:-0.297em">

In conclusion it should be mentioned that sometimes contact of order exactly <img class="inline-scan" src="../../scans/p0486/i006.png" alt="Original inline notation, page 461" width="61" height="41" style="width:0.755em;height:auto;vertical-align:-0.025em"> is described by saying: the curves have <img class="inline-scan" src="../scans/p0486/i007.png" alt="Original inline notation, page 461" width="560" height="85" style="width:6.928em;height:auto;vertical-align:-0.297em"> near points in common; of course, the precise meaning of such a statement obviously refers to a limiting process. If the curves have, in

[![Original typesetting on page 461, passage 1](../../scans/p0486/b001.png)](../../scans/p0486/b001.png)

the points <img class="inline-scan" src="../../scans/p0486/i008.png" alt="Original inline notation, page 461" width="78" height="77" style="width:0.965em;height:auto;vertical-align:-0.235em"> tend to <img class="inline-scan" src="../../scans/p0486/i009.png" alt="Original inline notation, page 461" width="73" height="71" style="width:0.903em;height:auto;vertical-align:-0.173em"> if necessary modifying one of the curves, then the limiting position might be expected to be that of two curves with a contact of order <img class="inline-scan" src="../../scans/p0486/i010.png" alt="Original inline notation, page 461" width="80" height="41" style="width:0.989em;height:auto;vertical-align:-0.025em"> For example, if we draw a circle through three

[![Original typesetting on page 461, passage 2](../../scans/p0486/b002.png)](../../scans/p0486/b002.png)

<img class="inline-scan" src="../../scans/p0486/i011.png" alt="Original inline notation, page 461" width="212" height="62" style="width:2.570em;height:auto;vertical-align:-0.036em"> *the Theory of Relative Maxima and Minima*

[![Original typesetting on page 461, passage 3](../../scans/p0486/b003.png)](../../scans/p0486/b003.png)

<img class="inline-scan" src="../scans/p0486/i012.png" alt="Original printed text, page 461" width="502" height="63" style="width:6.210em;height:auto;vertical-align:-0.037em"> <img class="inline-scan" src="../scans/p0486/i013.png" alt="Original printed text, page 461" width="1111" height="75" style="width:13.744em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../scans/p0486/i014.png" alt="Original printed text, page 461" width="439" height="62" style="width:5.431em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0486/i015.png" alt="Original printed text, page 461" width="392" height="85" style="width:4.849em;height:auto;vertical-align:-0.297em">

[![Original typesetting on page 461, passage 4](../../scans/p0486/b004.png)](../../scans/p0486/b004.png)

therefore, are sufficient conditions for the occurrence of a maximum or minimum. They are by no means necessary; for in the case when <img class="inline-scan" src="../../scans/p0486/i016.png" alt="Original inline notation, page 461" width="352" height="81" style="width:4.355em;height:auto;vertical-align:-0.223em"> there are three possibilities open; at the point in question the function may have a maximum or a minimum or neither. Examples of the three possibilities are given by the functions <img class="inline-scan" src="../../scans/p0486/i017.png" alt="Original inline notation, page 461" width="626" height="78" style="width:7.744em;height:auto;vertical-align:-0.173em"> <img class="inline-scan" src="../scans/p0486/i018.png" alt="Original inline notation, page 461" width="391" height="78" style="width:4.837em;height:auto;vertical-align:-0.198em"> at the point <img class="inline-scan" src="../../scans/p0486/i019.png" alt="Original inline notation, page 461" width="226" height="61" style="width:2.796em;height:auto;vertical-align:-0.012em"> Taylor's theorem at once enables us to make a general statement of sufficient conditions for a maximum or a

[![Original typesetting on page 461, passage 5](../../scans/p0486/b005.png)](../../scans/p0486/b005.png)

<img class="inline-scan" src="../../scans/p0486/i020.png" alt="Original inline notation, page 461" width="69" height="74" style="width:0.854em;height:auto;vertical-align:-0.173em"> the essential point is then to find whether the first nonvanishing term contains an even or an odd power of <img class="inline-scan" src="../../scans/p0486/i021.png" alt="Original inline notation, page 461" width="58" height="63" style="width:0.718em;height:auto;vertical-align:-0.025em"> In the first case we have a maximum or a minimum depending on whether the coefficient of <img class="inline-scan" src="../../scans/p0486/i022.png" alt="Original inline notation, page 461" width="40" height="62" style="width:0.495em;height:auto;vertical-align:-0.037em"> is negative or positive; in the second case we have a horizontal inflectional tangent and neither maximum nor minimum. The reader may complete the argument for himself using the formula for the

[![Original typesetting on page 461, passage 6](../../scans/p0486/b006.png)](../../scans/p0486/b006.png)

<img class="inline-scan" src="../../scans/p0486/i023.png" alt="Original inline notation, page 461" width="19" height="30" style="width:0.278em;height:auto;vertical-align:0.249em"> The necessary and sufficient condition given previously <img class="inline-scan" src="../../scans/p0486/i024.png" alt="Original inline notation, page 461" width="256" height="73" style="width:3.746em;height:auto;vertical-align:-0.278em"> however, is more general and more convenient in applications: provided the first derivative

[![Original typesetting on page 461, passage 7](../../scans/p0486/b007.png)](../../scans/p0486/b007.png)

<a id="page-487"></a>

## Page 462

[Original page](../../scans/p0487.png)

### [![Appendix I](../../scans/p0487/b001.png)](../../scans/p0487/b001.png) {#chapter-05-s7}

### [![A.I.1 Example of a Function Which Cannot Be Expanded in a Taylor Series](../../scans/p0487/b002.png)](../../scans/p0487/b002.png) {#chapter-05-s8}

The possibility of expressing a function by means of a Taylor series

[![Original typesetting on page 462, passage 3](../../scans/p0487/b003.png)](../../scans/p0487/b003.png)

For this reason <img class="inline-scan" src="../../scans/p0487/i001.png" alt="Original inline notation, page 462" width="172" height="84" style="width:2.004em;height:auto;vertical-align:-0.256em"> cannot be represented by a Taylor series in powers

[![Original typesetting on page 462, passage 4](../../scans/p0487/b004.png)](../../scans/p0487/b004.png)

In order that a function may be capable of being expanded in an infinite Taylor series, all its derivatives must necessarily exist at the point in question; however, this condition is by no means sufficient. A function for which all derivatives exist and are continuous throughout an interval still need not be capable of expansion in a Taylor series; that is, the remainder <img class="inline-scan" src="../../scans/p0487/i002.png" alt="Original inline notation, page 462" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.221em"> in Taylor's theorem may fail to tend to zero as <img class="inline-scan" src="../../scans/p0487/i003.png" alt="Original inline notation, page 462" width="42" height="41" style="width:0.489em;height:auto;vertical-align:-0.012em"> increases, no matter how small the interval is, in which we want to expand the function.

An important simple example of this phenomenon is the function

[![Original typesetting on page 462, passage 5](../../scans/p0487/b005.png)](../../scans/p0487/b005.png)

which we have already considered in the Appendix to Chapter <img class="inline-scan" src="../../scans/p0487/i004.png" alt="Original inline notation, page 462" width="60" height="74" style="width:0.699em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../scans/p0487/i005.png" alt="Original inline notation, page 462" width="247" height="82" style="width:2.878em;height:auto;vertical-align:-0.268em"> This function and all its derivatives are continuous in every interval, even at <img class="inline-scan" src="../../scans/p0487/i006.png" alt="Original inline notation, page 462" width="228" height="78" style="width:2.656em;height:auto;vertical-align:-0.210em"> and as we have seen, at this point all the deriv<img class="inline-scan" src="../scans/p0487/i007.png" alt="Original printed text, page 462" width="476" height="74" style="width:5.546em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../scans/p0487/i008.png" alt="Original printed text, page 462" width="787" height="81" style="width:9.169em;height:auto;vertical-align:-0.221em"> <img class="inline-scan" src="../scans/p0487/i009.png" alt="Original printed text, page 462" width="1185" height="86" style="width:13.806em;height:auto;vertical-align:-0.303em"> <img class="inline-scan" src="../scans/p0487/i010.png" alt="Original printed text, page 462" width="533" height="63" style="width:6.210em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0487/i011.png" alt="Original printed text, page 462" width="619" height="76" style="width:7.212em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../scans/p0487/i012.png" alt="Original printed text, page 462" width="593" height="85" style="width:6.909em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0487/i013.png" alt="Original printed text, page 462" width="695" height="65" style="width:8.097em;height:auto;vertical-align:-0.047em"> <img class="inline-scan" src="../scans/p0487/i014.png" alt="Original printed text, page 462" width="547" height="63" style="width:6.373em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0487/i015.png" alt="Original printed text, page 462" width="1008" height="85" style="width:11.744em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/p0487/i016.png" alt="Original printed text, page 462" width="873" height="84" style="width:10.171em;height:auto;vertical-align:-0.268em">

[![Original typesetting on page 462, passage 6](../../scans/p0487/b006.png)](../../scans/p0487/b006.png)

all the coefficients of the approximating polynomials <img class="inline-scan" src="../scans/p0487/i017.png" alt="Original inline notation, page 462" width="479" height="80" style="width:5.581em;height:auto;vertical-align:-0.198em"> no matter what value is chosen for <img class="inline-scan" src="../../scans/p0487/i018.png" alt="Original inline notation, page 462" width="59" height="41" style="width:0.687em;height:auto;vertical-align:-0.012em"> Thus the remainder remains <img class="inline-scan" src="../scans/p0487/i019.png" alt="Original printed text, page 462" width="720" height="83" style="width:8.388em;height:auto;vertical-align:-0.245em"> <img class="inline-scan" src="../scans/p0487/i020.png" alt="Original printed text, page 462" width="525" height="74" style="width:6.117em;height:auto;vertical-align:-0.151em"> <img class="inline-scan" src="../scans/p0487/i021.png" alt="Original printed text, page 462" width="731" height="84" style="width:8.517em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/p0487/i022.png" alt="Original printed text, page 462" width="464" height="85" style="width:5.406em;height:auto;vertical-align:-0.280em">

[![Original typesetting on page 462, passage 7](../../scans/p0487/b007.png)](../../scans/p0487/b007.png)

Incidentally, this function is useful for the construction of functions exhibiting intuitively unexpected phenomena. For example,

[![Original typesetting on page 462, passage 8](../../scans/p0487/b008.png)](../../scans/p0487/b008.png)

<a id="page-488"></a>

## Page 463

[Original page](../../scans/p0488.png)

<img class="inline-scan" src="../scans/p0488/i001.png" alt="Original printed text, page 463" width="451" height="80" style="width:5.412em;height:auto;vertical-align:-0.324em"> <img class="inline-scan" src="../scans/p0488/i002.png" alt="Original printed text, page 463" width="464" height="82" style="width:5.568em;height:auto;vertical-align:-0.300em"> <img class="inline-scan" src="../scans/p0488/i003.png" alt="Original printed text, page 463" width="535" height="79" style="width:6.420em;height:auto;vertical-align:-0.264em"> <img class="inline-scan" src="../scans/p0488/i004.png" alt="Original printed text, page 463" width="518" height="69" style="width:6.216em;height:auto;vertical-align:-0.120em"> <img class="inline-scan" src="../scans/p0488/i005.png" alt="Original printed text, page 463" width="424" height="70" style="width:5.088em;height:auto;vertical-align:-0.156em">

[![Original typesetting on page 463, passage 1](../../scans/p0488/b001.png)](../../scans/p0488/b001.png)

<img class="inline-scan" src="../scans/p0488/i006.png" alt="Original inline notation, page 463" width="315" height="59" style="width:3.780em;height:auto;vertical-align:-0.084em"> infinitely many times, and oscillates infinitely often.

### A.I.2 Zeros and Infinities of Functions {#chapter-05-s9}

<img class="inline-scan" src="../scans/p0488/i007.png" alt="Original printed text, page 463" width="415" height="77" style="width:5.030em;height:auto;vertical-align:-0.218em"> <img class="inline-scan" src="../scans/p0488/i008.png" alt="Original printed text, page 463" width="267" height="62" style="width:3.236em;height:auto;vertical-align:-0.024em">

The Taylor expansion of a <img class="inline-scan" src="../../scans/p0488/i009.png" alt="Original inline notation, page 463" width="450" height="85" style="width:5.400em;height:auto;vertical-align:-0.264em"> allows us to characterize the <img class="inline-scan" src="../scans/p0488/i010.png" alt="Original printed text, page 463" width="941" height="64" style="width:11.292em;height:auto;vertical-align:-0.036em"> <img class="inline-scan" src="../scans/p0488/i011.png" alt="Original printed text, page 463" width="1129" height="83" style="width:13.548em;height:auto;vertical-align:-0.240em"> <img class="inline-scan" src="../scans/p0488/i012.png" alt="Original printed text, page 463" width="361" height="84" style="width:4.332em;height:auto;vertical-align:-0.288em"> <img class="inline-scan" src="../../scans/p0488/i013.png" alt="Original inline notation, page 463" width="453" height="85" style="width:5.436em;height:auto;vertical-align:-0.300em"> has an exact <img class="inline-scan" src="../../scans/p0488/i014.png" alt="Original inline notation, page 463" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.012em"> zero at <img class="inline-scan" src="../../scans/p0488/i015.png" alt="Original inline notation, page 463" width="207" height="42" style="width:2.484em;height:auto;vertical-align:0.000em"> or that it vanishes there

[![Original typesetting on page 463, passage 2](../../scans/p0488/b002.png)](../../scans/p0488/b002.png)

<img class="inline-scan" src="../scans/p0488/i016.png" alt="Original inline notation, page 463" width="576" height="86" style="width:6.912em;height:auto;vertical-align:-0.324em"> We expressly assume that in the neighborhood the function has continuous derivatives at least to the <img class="inline-scan" src="../../scans/p0488/i017.png" alt="Original inline notation, page 463" width="113" height="62" style="width:1.356em;height:auto;vertical-align:-0.012em"> order. By our definition we imply that the Taylor series for the function in the neighborhood of the point can be written in the form

[![Original typesetting on page 463, passage 3](../../scans/p0488/b003.png)](../../scans/p0488/b003.png)

defined in Chapter <img class="inline-scan" src="../../scans/p0488/i018.png" alt="Original inline notation, page 463" width="323" height="83" style="width:3.876em;height:auto;vertical-align:-0.276em">

[![Original typesetting on page 463, passage 4](../../scans/p0488/b004.png)](../../scans/p0488/b004.png)

Taylor's theorem with the Lagrange form of the remainder, we obtain a series of expressions

[![Original typesetting on page 463, passage 5](../../scans/p0488/b005.png)](../../scans/p0488/b005.png)

in all of which the factors <img class="inline-scan" src="../scans/p0488/i019.png" alt="Original inline notation, page 463" width="226" height="88" style="width:2.712em;height:auto;vertical-align:-0.312em"> *be different,* whereas the factors

[![Original typesetting on page 463, passage 6](../../scans/p0488/b006.png)](../../scans/p0488/b006.png)

In these formulas, of course, the assumption is made that <img class="inline-scan" src="../../scans/p0488/i020.png" alt="Original inline notation, page 463" width="151" height="86" style="width:1.812em;height:auto;vertical-align:-0.300em"> vanishes of order <img class="inline-scan" src="../../scans/p0488/i021.png" alt="Original inline notation, page 463" width="220" height="69" style="width:2.640em;height:auto;vertical-align:-0.180em">

<img class="inline-scan" src="../../scans/p0488/i022.png" alt="Original inline notation, page 463" width="60" height="61" style="width:0.727em;height:auto;vertical-align:0.012em"> *Infinity of Order* <img class="inline-scan" src="../../scans/p0488/i023.png" alt="Original inline notation, page 463" width="33" height="39" style="width:0.400em;height:auto;vertical-align:-0.012em">

If a function <img class="inline-scan" src="../../scans/p0488/i024.png" alt="Original inline notation, page 463" width="142" height="83" style="width:1.704em;height:auto;vertical-align:-0.216em"> is defined at all points in a neighborhood of the

[![Original typesetting on page 463, passage 7](../../scans/p0488/b007.png)](../../scans/p0488/b007.png)

<img class="inline-scan" src="../scans/p0488/i025.png" alt="Original printed text, page 463" width="693" height="64" style="width:8.316em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0488/i026.png" alt="Original printed text, page 463" width="562" height="62" style="width:6.744em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0488/i027.png" alt="Original printed text, page 463" width="551" height="75" style="width:6.612em;height:auto;vertical-align:-0.168em"> <img class="inline-scan" src="../scans/p0488/i028.png" alt="Original printed text, page 463" width="595" height="64" style="width:7.140em;height:auto;vertical-align:-0.036em">

<a id="page-489"></a>

## Page 464

[Original page](../../scans/p0489.png)

possesses a <img class="inline-scan" src="../../scans/p0489/i001.png" alt="Original inline notation, page 464" width="199" height="73" style="width:2.412em;height:auto;vertical-align:-0.182em"> zero, we say that the function <img class="inline-scan" src="../../scans/p0489/i002.png" alt="Original inline notation, page 464" width="140" height="84" style="width:1.697em;height:auto;vertical-align:-0.255em"> becomes infinite of

[![Original typesetting on page 464, passage 1](../../scans/p0489/b001.png)](../../scans/p0489/b001.png)

These definitions are in agreement with the conventions already laid <img class="inline-scan" src="../scans/p0489/i003.png" alt="Original inline notation, page 464" width="776" height="78" style="width:9.406em;height:auto;vertical-align:-0.218em"> regarding the behavior of a function.

### A.I.3 Indeterminate Expressions {#chapter-05-s10}

We now discuss in a more precise manner, the *"indeterminate*

[![Original typesetting on page 464, passage 2](../../scans/p0489/b002.png)](../../scans/p0489/b002.png)

<img class="inline-scan" src="../scans/p0489/i004.png" alt="Original printed text, page 464" width="450" height="62" style="width:5.455em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0489/i005.png" alt="Original printed text, page 464" width="819" height="85" style="width:9.927em;height:auto;vertical-align:-0.291em"> <img class="inline-scan" src="../scans/p0489/i006.png" alt="Original printed text, page 464" width="1175" height="89" style="width:14.242em;height:auto;vertical-align:-0.303em"> We shall always assign to such functions the value

[![Original typesetting on page 464, passage 3](../../scans/p0489/b003.png)](../../scans/p0489/b003.png)

provided this limit exists.

These limiting values can be characterized by a simple rule, known <img class="inline-scan" src="../scans/p0489/i007.png" alt="Original inline notation, page 464" width="527" height="84" style="width:6.388em;height:auto;vertical-align:-0.255em"> *rule,* for which we assume that all derivatives <img class="inline-scan" src="../scans/p0489/i008.png" alt="Original inline notation, page 464" width="342" height="84" style="width:4.145em;height:auto;vertical-align:-0.267em"> that arise are continuous in an interval containing <img class="inline-scan" src="../../scans/p0489/i009.png" alt="Original inline notation, page 464" width="59" height="42" style="width:0.715em;height:auto;vertical-align:-0.036em"> We furthermore assume that the denominator <img class="inline-scan" src="../../scans/p0489/i010.png" alt="Original inline notation, page 464" width="139" height="83" style="width:1.685em;height:auto;vertical-align:-0.279em"> vanishes at <img class="inline-scan" src="../../scans/p0489/i011.png" alt="Original inline notation, page 464" width="207" height="42" style="width:2.509em;height:auto;vertical-align:-0.024em"> to an order <img class="inline-scan" src="../scans/p0489/i012.png" alt="Original inline notation, page 464" width="181" height="54" style="width:2.194em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0489/i013.png" alt="Original printed text, page 464" width="576" height="83" style="width:6.982em;height:auto;vertical-align:-0.267em"> <img class="inline-scan" src="../scans/p0489/i014.png" alt="Original printed text, page 464" width="897" height="83" style="width:10.873em;height:auto;vertical-align:-0.279em"> <img class="inline-scan" src="../scans/p0489/i015.png" alt="Original printed text, page 464" width="961" height="85" style="width:11.649em;height:auto;vertical-align:-0.255em"> not become infinite at <img class="inline-scan" src="../../scans/p0489/i016.png" alt="Original inline notation, page 464" width="225" height="43" style="width:2.727em;height:auto;vertical-align:-0.036em"> Then the rule states

[![Original typesetting on page 464, passage 4](../../scans/p0489/b004.png)](../../scans/p0489/b004.png)

By the definition of continuity, the function <img class="inline-scan" src="../../scans/p0489/i017.png" alt="Original inline notation, page 464" width="141" height="84" style="width:1.709em;height:auto;vertical-align:-0.255em"> is then continuous <img class="inline-scan" src="../scans/p0489/i018.png" alt="Original printed text, page 464" width="497" height="73" style="width:6.024em;height:auto;vertical-align:-0.158em"> <img class="inline-scan" src="../scans/p0489/i019.png" alt="Original printed text, page 464" width="612" height="83" style="width:7.418em;height:auto;vertical-align:-0.279em"> <img class="inline-scan" src="../scans/p0489/i020.png" alt="Original printed text, page 464" width="464" height="74" style="width:5.624em;height:auto;vertical-align:-0.182em"> <img class="inline-scan" src="../scans/p0489/i021.png" alt="Original printed text, page 464" width="802" height="88" style="width:9.721em;height:auto;vertical-align:-0.303em"> continuous in an interval about <img class="inline-scan" src="../../scans/p0489/i022.png" alt="Original inline notation, page 464" width="60" height="43" style="width:0.727em;height:auto;vertical-align:-0.036em">

The proof follows immediately from the results of <img class="inline-scan" src="../scans/p0489/i023.png" alt="Original inline notation, page 464" width="524" height="85" style="width:6.352em;height:auto;vertical-align:-0.279em"> <img class="inline-scan" src="../scans/p0489/i024.png" alt="Original printed text, page 464" width="995" height="86" style="width:12.061em;height:auto;vertical-align:-0.279em"> <img class="inline-scan" src="../scans/p0489/i025.png" alt="Original printed text, page 464" width="778" height="84" style="width:9.430em;height:auto;vertical-align:-0.267em"> <img class="inline-scan" src="../scans/p0489/i026.png" alt="Original printed text, page 464" width="656" height="85" style="width:7.952em;height:auto;vertical-align:-0.303em">

[![Original typesetting on page 464, passage 5](../../scans/p0489/b005.png)](../../scans/p0489/b005.png)

whence the continuity of the numerator and denominator, and the nonvanishing of <img class="inline-scan" src="../scans/p0489/i027.png" alt="Original inline notation, page 464" width="588" height="91" style="width:7.127em;height:auto;vertical-align:-0.279em"> We can express the meaning of the last equations in the following way: if the numerator and denominator

[![Original typesetting on page 464, passage 6](../../scans/p0489/b006.png)](../../scans/p0489/b006.png)

the limiting value as <img class="inline-scan" src="../../scans/p0489/i028.png" alt="Original inline notation, page 464" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.061em"> tends to <img class="inline-scan" src="../../scans/p0489/i029.png" alt="Original inline notation, page 464" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.012em"> by differentiating the numerator and denominator an equal number of times until at least one of the derivatives is not zero at the point. <img class="inline-scan" src="../scans/p0489/i030.png" alt="Original inline notation, page 464" width="167" height="62" style="width:2.024em;height:auto;vertical-align:-0.012em"> encounter a nonvanishing derivative in the denominator before one appears in the numerator, the fraction

<a id="page-490"></a>

## Page 465

[Original page](../../scans/p0490.png)

[![Original typesetting on page 465, passage 1](../../scans/p0490/b001.png)](../../scans/p0490/b001.png)

tends to zero. If a nonvanishing derivative in the numerator is met before one in the denominator, the absolute value of the fraction

[![Original typesetting on page 465, passage 2](../scans/p0490/b002.png)](../scans/p0490/b002.png)

We thus have a method of evaluating the so-called "indeterminate <img class="inline-scan" src="../scans/p0490/i001.png" alt="Original inline notation, page 465" width="571" height="88" style="width:6.921em;height:auto;vertical-align:-0.279em"> that is, of determining the limiting value of a quotient in which the numerator and denominator tend to zero.

We can arrive at our results in a somewhat different way by basing

[![Original typesetting on page 465, passage 3](../../scans/p0490/b003.png)](../../scans/p0490/b003.png)

the proof on the generalized mean value theorem instead of on Taylor's <img class="inline-scan" src="../scans/p0490/i002.png" alt="Original inline notation, page 465" width="716" height="84" style="width:8.679em;height:auto;vertical-align:-0.291em"> Accordingly, if <img class="inline-scan" src="../../scans/p0490/i003.png" alt="Original inline notation, page 465" width="333" height="87" style="width:4.036em;height:auto;vertical-align:-0.279em"> in a neighborhood of the point <img class="inline-scan" src="../../scans/p0490/i004.png" alt="Original inline notation, page 465" width="61" height="55" style="width:0.739em;height:auto;vertical-align:-0.182em"> we have

[![Original typesetting on page 465, passage 4](../../scans/p0490/b004.png)](../../scans/p0490/b004.png)

<img class="inline-scan" src="../scans/p0490/i005.png" alt="Original inline notation, page 465" width="282" height="64" style="width:3.418em;height:auto;vertical-align:-0.036em"> is the same in both numerator and denominator. Hence, in

[![Original typesetting on page 465, passage 5](../../scans/p0490/b005.png)](../../scans/p0490/b005.png)

it being assumed that the limit on the right exists.

[![Original typesetting on page 465, passage 6](../../scans/p0490/b006.png)](../../scans/p0490/b006.png)

first index <img class="inline-scan" src="../../scans/p0490/i006.png" alt="Original inline notation, page 465" width="48" height="57" style="width:0.582em;height:auto;vertical-align:-0.242em"> for which it is no longer true that simultaneously <img class="inline-scan" src="../../scans/p0490/i007.png" alt="Original inline notation, page 465" width="323" height="80" style="width:3.915em;height:auto;vertical-align:-0.206em">

[![Original typesetting on page 465, passage 7](../../scans/p0490/b007.png)](../../scans/p0490/b007.png)

an expression in which we include the case when both sides are

[![Original typesetting on page 465, passage 8](../../scans/p0490/b008.png)](../../scans/p0490/b008.png)

<a id="page-491"></a>

## Page 466

[Original page](../../scans/p0491.png)

[![Original typesetting on page 466, passage 1](../scans/p0491/b001.png)](../scans/p0491/b001.png)

indeterminate forms can also be reduced to the case we have considered; for example, the limit of

[![Original typesetting on page 466, passage 2](../../scans/p0491/b002.png)](../../scans/p0491/b002.png)

<img class="inline-scan" src="../scans/p0491/i001.png" alt="Original inline notation, page 466" width="136" height="44" style="width:1.584em;height:auto;vertical-align:-0.012em"> tends to zero, is the limit of the difference of two expressions both

[![Original typesetting on page 466, passage 3](../../scans/p0491/b003.png)](../../scans/p0491/b003.png)

the transformation

[![Original typesetting on page 466, passage 4](../../scans/p0491/b004.png)](../../scans/p0491/b004.png)

we at once arrive at an expression whose limit as <img class="inline-scan" src="../../scans/p0491/i002.png" alt="Original inline notation, page 466" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.012em"> tends to zero is determined by our rule to be

[![Original typesetting on page 466, passage 5](../../scans/p0491/b005.png)](../../scans/p0491/b005.png)

*Derivatives of Indeterminate Forms*

The expressions <img class="inline-scan" src="../../scans/p0491/i003.png" alt="Original inline notation, page 466" width="567" height="87" style="width:6.606em;height:auto;vertical-align:-0.256em"> defined at <img class="inline-scan" src="../../scans/p0491/i004.png" alt="Original inline notation, page 466" width="207" height="44" style="width:2.412em;height:auto;vertical-align:-0.012em"> by our rule are not

[![Original typesetting on page 466, passage 6](../../scans/p0491/b006.png)](../../scans/p0491/b006.png)

<img class="inline-scan" src="../scans/p0491/i005.png" alt="Original inline notation, page 466" width="198" height="82" style="width:2.307em;height:auto;vertical-align:-0.256em"> have continuous derivatives of sufficiently high order.

It suffices for us to establish this fact in the case where <img class="inline-scan" src="../../scans/p0491/i006.png" alt="Original inline notation, page 466" width="47" height="63" style="width:0.548em;height:auto;vertical-align:-0.268em"> vanishes to

[![Original typesetting on page 466, passage 7](../../scans/p0491/b007.png)](../../scans/p0491/b007.png)

<img class="inline-scan" src="../scans/p0491/i007.png" alt="Original printed text, page 466" width="449" height="84" style="width:5.231em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../scans/p0491/i008.png" alt="Original printed text, page 466" width="563" height="63" style="width:6.559em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0491/i009.png" alt="Original printed text, page 466" width="612" height="64" style="width:7.130em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../scans/p0491/i010.png" alt="Original printed text, page 466" width="783" height="75" style="width:9.122em;height:auto;vertical-align:-0.151em">

[![Original typesetting on page 466, passage 8](../../scans/p0491/b008.png)](../../scans/p0491/b008.png)

applying our rule

[![Original typesetting on page 466, passage 9](../../scans/p0491/b009.png)](../../scans/p0491/b009.png)

more, as

[![Original typesetting on page 466, passage 10](../../scans/p0491/b010.png)](../../scans/p0491/b010.png)

<a id="page-492"></a>

## Page 467

[Original page](../../scans/p0492.png)

[![Original typesetting on page 467, passage 1](../../scans/p0492/b001.png)](../../scans/p0492/b001.png)

Similar rules for indefinite forms hold for <img class="inline-scan" src="../scans/p0492/i001.png" alt="Original inline notation, page 467" width="928" height="78" style="width:10.918em;height:auto;vertical-align:-0.188em">

[![Original typesetting on page 467, passage 2](../../scans/p0492/b002.png)](../../scans/p0492/b002.png)

The proof follows again from the mean value theorem of differential

[![Original typesetting on page 467, passage 3](../../scans/p0492/b003.png)](../../scans/p0492/b003.png)

### [![A.I.4 The Convergence of the Taylor Series of a Function with Nonnegative Derivatives of All Orders](../../scans/p0492/b004.png)](../../scans/p0492/b004.png) {#chapter-05-s11}

We insert a general theorem concerning the convergence of Taylor's expansion for functions all of whose derivatives are nonnegative.

Consider the class <img class="inline-scan" src="../scans/p0492/i002.png" alt="Original inline notation, page 467" width="594" height="79" style="width:6.988em;height:auto;vertical-align:-0.212em"> differentiable to all orders on the closed interval <img class="inline-scan" src="../scans/p0492/i003.png" alt="Original inline notation, page 467" width="394" height="77" style="width:4.635em;height:auto;vertical-align:-0.200em"> all of whose derivatives are nonnegative on this interval:

[![Original typesetting on page 467, passage 5](../../scans/p0492/b005.png)](../../scans/p0492/b005.png)

We shall show: For every such function the corresponding Taylor

[![Original typesetting on page 467, passage 6](../../scans/p0492/b006.png)](../../scans/p0492/b006.png)

For the proof we start with the observation <img class="inline-scan" src="../scans/p0492/i004.png" alt="Original inline notation, page 467" width="482" height="81" style="width:5.671em;height:auto;vertical-align:-0.188em"> by assumption and hence

[![Original typesetting on page 467, passage 7](../../scans/p0492/b007.png)](../../scans/p0492/b007.png)

Assume first that <img class="inline-scan" src="../scans/p0492/i005.png" alt="Original inline notation, page 467" width="763" height="75" style="width:8.976em;height:auto;vertical-align:-0.153em"> Then all of the terms on the right-hand side are nonnegative <img class="inline-scan" src="../../scans/p0492/i006.png" alt="Original inline notation, page 467" width="22" height="37" style="width:0.259em;height:auto;vertical-align:0.306em"> and so each is not greater than the

[![Original typesetting on page 467, passage 8](../../scans/p0492/b008.png)](../../scans/p0492/b008.png)

<a id="page-493"></a>

## Page 468

[Original page](../../scans/p0493.png)

value of the left-hand side or than <img class="inline-scan" src="../scans/p0493/i001.png" alt="Original inline notation, page 468" width="310" height="73" style="width:3.758em;height:auto;vertical-align:-0.158em">

[![Original typesetting on page 468, passage 1](../../scans/p0493/b001.png)](../../scans/p0493/b001.png)

know there exists some <img class="inline-scan" src="../scans/p0493/i002.png" alt="Original inline notation, page 468" width="36" height="63" style="width:0.436em;height:auto;vertical-align:-0.024em"> in the interval <img class="inline-scan" src="../scans/p0493/i003.png" alt="Original inline notation, page 468" width="394" height="78" style="width:4.776em;height:auto;vertical-align:-0.218em"> such that

[![Original typesetting on page 468, passage 2](../../scans/p0493/b002.png)](../../scans/p0493/b002.png)

We then have

[![Original typesetting on page 468, passage 3](../../scans/p0493/b003.png)](../../scans/p0493/b003.png)

thus Taylor's series tends to the <img class="inline-scan" src="../scans/p0493/i004.png" alt="Original inline notation, page 468" width="730" height="79" style="width:8.849em;height:auto;vertical-align:-0.206em">

For negative <img class="inline-scan" src="../scans/p0493/i005.png" alt="Original inline notation, page 468" width="60" height="76" style="width:0.727em;height:auto;vertical-align:-0.145em"> the fact that <img class="inline-scan" src="../scans/p0493/i006.png" alt="Original inline notation, page 468" width="93" height="75" style="width:1.127em;height:auto;vertical-align:-0.218em"> tends to zero with increasing <img class="inline-scan" src="../scans/p0493/i007.png" alt="Original inline notation, page 468" width="38" height="41" style="width:0.461em;height:auto;vertical-align:0.000em"> follows by using the Lagrange form <img class="inline-scan" src="../scans/p0493/i008.png" alt="Original inline notation, page 468" width="706" height="86" style="width:8.558em;height:auto;vertical-align:-0.279em">

[![Original typesetting on page 468, passage 4](../../scans/p0493/b004.png)](../../scans/p0493/b004.png)

<img class="inline-scan" src="../scans/p0493/i009.png" alt="Original inline notation, page 468" width="378" height="80" style="width:4.582em;height:auto;vertical-align:-0.194em"> is nonnegative and <img class="inline-scan" src="../scans/p0493/i010.png" alt="Original inline notation, page 468" width="405" height="81" style="width:4.909em;height:auto;vertical-align:-0.218em"> is monotone nondecreasing.

[![Original typesetting on page 468, passage 5](../../scans/p0493/b005.png)](../../scans/p0493/b005.png)

<a id="page-494"></a>

## Page 469

[Original page](../../scans/p0494.png)

[![Original typesetting on page 469, passage 1](../../scans/p0494/b001.png)](../../scans/p0494/b001.png)

We note that our result is still true if we assume the inequality

[![Original typesetting on page 469, passage 2](../../scans/p0494/b002.png)](../../scans/p0494/b002.png)

sufficiently large. This proves that <img class="inline-scan" src="../scans/p0494/i001.png" alt="Original inline notation, page 469" width="142" height="84" style="width:1.704em;height:auto;vertical-align:-0.288em"> can be expanded in powers of <img class="inline-scan" src="../scans/p0494/i002.png" alt="Original inline notation, page 469" width="61" height="53" style="width:0.732em;height:auto;vertical-align:-0.144em"> and the same result follows then for the function <img class="inline-scan" src="../scans/p0494/i003.png" alt="Original inline notation, page 469" width="60" height="76" style="width:0.720em;height:auto;vertical-align:-0.204em"> which differs from <img class="inline-scan" src="../scans/p0494/i004.png" alt="Original inline notation, page 469" width="48" height="63" style="width:0.576em;height:auto;vertical-align:-0.276em"> only by a polynomial.

The theorem on the binomial series <img class="inline-scan" src="../../scans/p0494/i005.png" alt="Original inline notation, page 469" width="278" height="83" style="width:3.336em;height:auto;vertical-align:-0.276em"> is an immediate consequence of this result: We change the notation slightly and consider

[![Original typesetting on page 469, passage 3](../../scans/p0494/b003.png)](../../scans/p0494/b003.png)

<img class="inline-scan" src="../scans/p0494/i006.png" alt="Original inline notation, page 469" width="146" height="85" style="width:1.752em;height:auto;vertical-align:-0.228em"> are then given by

[![Original typesetting on page 469, passage 4](../../scans/p0494/b004.png)](../../scans/p0494/b004.png)

Since the binomial coefficients

[![Original typesetting on page 469, passage 5](../../scans/p0494/b005.png)](../../scans/p0494/b005.png)

the function <img class="inline-scan" src="../scans/p0494/i007.png" alt="Original inline notation, page 469" width="496" height="83" style="width:5.952em;height:auto;vertical-align:-0.240em"> belongs to the class of functions with nonnegative derivatives from some order on when we limit <img class="inline-scan" src="../../scans/p0494/i008.png" alt="Original inline notation, page 469" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> to values

[![Original typesetting on page 469, passage 6](../../scans/p0494/b006.png)](../../scans/p0494/b006.png)

general theorem proves that

[![Original typesetting on page 469, passage 7](../../scans/p0494/b007.png)](../../scans/p0494/b007.png)

<a id="page-495"></a>

## Page 470

[Original page](../../scans/p0495.png)

### [![Appendix II Interpolation](../../scans/p0495/b001.png)](../../scans/p0495/b001.png) {#chapter-05-s12}

### [![A.II.1 The Problem of Interpolation. Uniqueness](../../scans/p0495/b002.png)](../../scans/p0495/b002.png) {#chapter-05-s13}

The Taylor polynomial <img class="inline-scan" src="../../scans/p0495/i001.png" alt="Original inline notation, page 470" width="182" height="80" style="width:2.162em;height:auto;vertical-align:-0.190em"> approximates the function <img class="inline-scan" src="../scans/p0495/i002.png" alt="Original inline notation, page 470" width="271" height="79" style="width:3.220em;height:auto;vertical-align:-0.214em"> such a way that the graphs of <img class="inline-scan" src="../scans/p0495/i003.png" alt="Original inline notation, page 470" width="525" height="80" style="width:6.238em;height:auto;vertical-align:-0.202em"> have contact of order <img class="inline-scan" src="../../scans/p0495/i004.png" alt="Original inline notation, page 470" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.036em">

[![Original typesetting on page 470, passage 3](../../scans/p0495/b003.png)](../../scans/p0495/b003.png)

points "infinitely near" to <img class="inline-scan" src="../../scans/p0495/i005.png" alt="Original inline notation, page 470" width="59" height="41" style="width:0.701em;height:auto;vertical-align:0.000em"> We might "resolve" the point with

[![Original typesetting on page 470, passage 4](../../scans/p0495/b004.png)](../../scans/p0495/b004.png)

seek an approximation to <img class="inline-scan" src="../../scans/p0495/i006.png" alt="Original inline notation, page 470" width="151" height="79" style="width:1.794em;height:auto;vertical-align:-0.190em"> by a polynomial <img class="inline-scan" src="../../scans/p0495/i007.png" alt="Original inline notation, page 470" width="142" height="84" style="width:1.687em;height:auto;vertical-align:-0.238em"> of degree <img class="inline-scan" src="../scans/p0495/i008.png" alt="Original inline notation, page 470" width="276" height="63" style="width:3.279em;height:auto;vertical-align:-0.036em"> coincides with <img class="inline-scan" src="../../scans/p0495/i009.png" alt="Original inline notation, page 470" width="150" height="79" style="width:1.782em;height:auto;vertical-align:-0.178em"> at these points. This polynomial, as it turns out, is determined uniquely by a system of linear equations. By a passage to

[![Original typesetting on page 470, passage 5](../../scans/p0495/b005.png)](../../scans/p0495/b005.png)

"interpolation," that is, the approximation by polynomials coinciding with <img class="inline-scan" src="../../scans/p0495/i010.png" alt="Original inline notation, page 470" width="151" height="79" style="width:1.794em;height:auto;vertical-align:-0.178em"> in distinct points is of great importance in many applications. The following discussion will give a brief account of the theory of interpolation.

We consider the following problem: Determine a polynomial

[![Original typesetting on page 470, passage 6](../../scans/p0495/b006.png)](../../scans/p0495/b006.png)

If the <img class="inline-scan" src="../../scans/p0495/i011.png" alt="Original inline notation, page 470" width="380" height="79" style="width:4.515em;height:auto;vertical-align:-0.166em"> are the <img class="inline-scan" src="../scans/p0495/i012.png" alt="Original inline notation, page 470" width="582" height="80" style="width:6.915em;height:auto;vertical-align:-0.190em"> assumed by a given (possibly less elementary) function <img class="inline-scan" src="../../scans/p0495/i013.png" alt="Original inline notation, page 470" width="150" height="79" style="width:1.782em;height:auto;vertical-align:-0.178em"> at the points <img class="inline-scan" src="../../scans/p0495/i014.png" alt="Original inline notation, page 470" width="88" height="59" style="width:1.046em;height:auto;vertical-align:-0.202em"> then the polynomial <img class="inline-scan" src="../../scans/p0495/i015.png" alt="Original inline notation, page 470" width="140" height="84" style="width:1.663em;height:auto;vertical-align:-0.226em"> will be named the *interpolation polynomial* of <img class="inline-scan" src="../../scans/p0495/i016.png" alt="Original inline notation, page 470" width="114" height="62" style="width:1.354em;height:auto;vertical-align:-0.024em"> degree of the <img class="inline-scan" src="../scans/p0495/i017.png" alt="Original printed text, page 470" width="589" height="78" style="width:6.998em;height:auto;vertical-align:-0.166em"> <img class="inline-scan" src="../scans/p0495/i018.png" alt="Original printed text, page 470" width="883" height="84" style="width:10.491em;height:auto;vertical-align:-0.238em">

There can at most be one such polynomial of <img class="inline-scan" src="../../scans/p0495/i019.png" alt="Original inline notation, page 470" width="114" height="63" style="width:1.354em;height:auto;vertical-align:-0.036em"> degree, for if there were two different such polynomials <img class="inline-scan" src="../scans/p0495/i020.png" alt="Original inline notation, page 470" width="484" height="85" style="width:5.751em;height:auto;vertical-align:-0.250em"> then their difference

[![Original typesetting on page 470, passage 7](../../scans/p0495/b007.png)](../../scans/p0495/b007.png)

We can prove the *uniqueness* of the interpolation polynomial by yet another method, based on the

[![Original typesetting on page 470, passage 8](../../scans/p0495/b008.png)](../../scans/p0495/b008.png)

*derivatives of order up* <img class="inline-scan" src="../scans/p0495/i021.png" alt="Original inline notation, page 470" width="220" height="58" style="width:2.694em;height:auto;vertical-align:0.012em"> *an interval, and vanishes at least at* <img class="inline-scan" src="../scans/p0495/i022.png" alt="Original inline notation, page 470" width="201" height="70" style="width:2.461em;height:auto;vertical-align:-0.086em">

[![Original typesetting on page 470, passage 9](../../scans/p0495/b009.png)](../../scans/p0495/b009.png)

<img class="inline-scan" src="../../scans/p0495/i023.png" alt="Original inline notation, page 470" width="21" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> For we would have

[![Original typesetting on page 470, passage 10](../../scans/p0495/b010.png)](../../scans/p0495/b010.png)

<a id="page-496"></a>

## Page 471

[Original page](../../scans/p0496.png)

*distinct points* <img class="inline-scan" src="../scans/p0496/i001.png" alt="Original inline notation, page 471" width="591" height="79" style="width:7.237em;height:auto;vertical-align:-0.196em"> *the interval, then there is* <img class="inline-scan" src="../scans/p0496/i002.png" alt="Original inline notation, page 471" width="519" height="85" style="width:6.355em;height:auto;vertical-align:-0.269em"> <img class="inline-scan" src="../scans/p0496/i003.png" alt="Original printed text, page 471" width="477" height="79" style="width:5.841em;height:auto;vertical-align:-0.220em"> <img class="inline-scan" src="../scans/p0496/i004.png" alt="Original printed text, page 471" width="1046" height="82" style="width:12.808em;height:auto;vertical-align:-0.233em">

<img class="inline-scan" src="../scans/p0496/i005.png" alt="Original inline notation, page 471" width="243" height="61" style="width:2.916em;height:auto;vertical-align:-0.012em"> The general theorem follows easily from the special case <img class="inline-scan" src="../../scans/p0496/i006.png" alt="Original inline notation, page 471" width="202" height="60" style="width:2.424em;height:auto;vertical-align:0.012em"> which is the Rolle theorem proved on <img class="inline-scan" src="../scans/p0496/i007.png" alt="Original inline notation, page 471" width="238" height="83" style="width:2.856em;height:auto;vertical-align:-0.288em"> Let the numbers <img class="inline-scan" src="../scans/p0496/i008.png" alt="Original inline notation, page 471" width="487" height="59" style="width:5.844em;height:auto;vertical-align:-0.168em"> be arranged in increasing order. Then by the mean value theorem (or by Rolle's theorem) the first derivative <img class="inline-scan" src="../../scans/p0496/i009.png" alt="Original inline notation, page 471" width="173" height="84" style="width:2.076em;height:auto;vertical-align:-0.228em"> must vanish

[![Original typesetting on page 471, passage 1](../../scans/p0496/b001.png)](../../scans/p0496/b001.png)

consideration applied to <img class="inline-scan" src="../../scans/p0496/i010.png" alt="Original inline notation, page 471" width="193" height="81" style="width:2.316em;height:auto;vertical-align:-0.192em"> and the intervals between its zeros tells

[![Original typesetting on page 471, passage 2](../../scans/p0496/b002.png)](../../scans/p0496/b002.png)

repeatedly, the assertion is proved.

We now apply this theorem to the difference

[![Original typesetting on page 471, passage 3](../../scans/p0496/b003.png)](../../scans/p0496/b003.png)

These considerations can be extended to the case where the <img class="inline-scan" src="../scans/p0496/i011.png" alt="Original inline notation, page 471" width="211" height="61" style="width:2.532em;height:auto;vertical-align:-0.204em"> not all distinct from each other and, perhaps, <img class="inline-scan" src="../../scans/p0496/i012.png" alt="Original inline notation, page 471" width="33" height="42" style="width:0.396em;height:auto;vertical-align:-0.012em"> of the values <img class="inline-scan" src="../../scans/p0496/i013.png" alt="Original inline notation, page 471" width="69" height="60" style="width:0.828em;height:auto;vertical-align:-0.228em">

[![Original typesetting on page 471, passage 4](../../scans/p0496/b004.png)](../../scans/p0496/b004.png)

shall then require that <img class="inline-scan" src="../../scans/p0496/i014.png" alt="Original inline notation, page 471" width="141" height="84" style="width:1.692em;height:auto;vertical-align:-0.264em"> and the derivatives <img class="inline-scan" src="../scans/p0496/i015.png" alt="Original inline notation, page 471" width="672" height="84" style="width:8.064em;height:auto;vertical-align:-0.264em"> <img class="inline-scan" src="../scans/p0496/i016.png" alt="Original printed text, page 471" width="522" height="64" style="width:6.264em;height:auto;vertical-align:0.012em"> <img class="inline-scan" src="../scans/p0496/i017.png" alt="Original printed text, page 471" width="651" height="84" style="width:7.812em;height:auto;vertical-align:-0.252em"> <img class="inline-scan" src="../scans/p0496/i018.png" alt="Original printed text, page 471" width="547" height="78" style="width:6.564em;height:auto;vertical-align:-0.192em"> <img class="inline-scan" src="../scans/p0496/i019.png" alt="Original printed text, page 471" width="696" height="86" style="width:8.352em;height:auto;vertical-align:-0.276em">

[![Original typesetting on page 471, passage 5](../../scans/p0496/b005.png)](../../scans/p0496/b005.png)

### A.II.2 Construction of the Solution. Newton’s Interpolation Formula {#chapter-05-s14}

We shall now construct an interpolation polynomial <img class="inline-scan" src="../scans/p0496/i020.png" alt="Original inline notation, page 471" width="418" height="83" style="width:5.016em;height:auto;vertical-align:-0.240em"> <img class="inline-scan" src="../scans/p0496/i021.png" alt="Original printed text, page 471" width="427" height="83" style="width:5.124em;height:auto;vertical-align:-0.192em"> <img class="inline-scan" src="../scans/p0496/i022.png" alt="Original printed text, page 471" width="1128" height="90" style="width:13.536em;height:auto;vertical-align:-0.228em"> <img class="inline-scan" src="../scans/p0496/i023.png" alt="Original printed text, page 471" width="722" height="62" style="width:8.664em;height:auto;vertical-align:0.024em"> <img class="inline-scan" src="../scans/p0496/i024.png" alt="Original printed text, page 471" width="136" height="62" style="width:1.632em;height:auto;vertical-align:0.036em"> a stepwise manner, we shall begin with the constant <img class="inline-scan" src="../../scans/p0496/i025.png" alt="Original inline notation, page 471" width="70" height="78" style="width:0.840em;height:auto;vertical-align:-0.204em"> which is a <img class="inline-scan" src="../scans/p0496/i026.png" alt="Original inline notation, page 471" width="868" height="89" style="width:10.416em;height:auto;vertical-align:-0.252em"> order which for all <img class="inline-scan" src="../../scans/p0496/i027.png" alt="Original inline notation, page 471" width="43" height="38" style="width:0.516em;height:auto;vertical-align:0.036em"> and, in particular, for <img class="inline-scan" src="../../scans/p0496/i028.png" alt="Original inline notation, page 471" width="242" height="58" style="width:2.904em;height:auto;vertical-align:-0.144em"> assumes the value <img class="inline-scan" src="../../scans/p0496/i029.png" alt="Original inline notation, page 471" width="286" height="78" style="width:3.432em;height:auto;vertical-align:-0.168em"> To it we add a polynomial of first

[![Original typesetting on page 471, passage 6](../../scans/p0496/b006.png)](../../scans/p0496/b006.png)

then we determine <img class="inline-scan" src="../../scans/p0496/i030.png" alt="Original inline notation, page 471" width="83" height="77" style="width:0.996em;height:auto;vertical-align:-0.168em"> such that the sum has for <img class="inline-scan" src="../../scans/p0496/i031.png" alt="Original inline notation, page 471" width="257" height="58" style="width:3.084em;height:auto;vertical-align:-0.180em"> the correct <img class="inline-scan" src="../scans/p0496/i032.png" alt="Original inline notation, page 471" width="307" height="78" style="width:3.684em;height:auto;vertical-align:-0.156em"> The resulting polynomial of first degree we name <img class="inline-scan" src="../../scans/p0496/i033.png" alt="Original inline notation, page 471" width="190" height="85" style="width:2.280em;height:auto;vertical-align:-0.216em"> Now we add to <img class="inline-scan" src="../../scans/p0496/i034.png" alt="Original inline notation, page 471" width="170" height="83" style="width:2.040em;height:auto;vertical-align:-0.192em"> a polynomial of second order which vanishes for

[![Original typesetting on page 471, passage 7](../../scans/p0496/b007.png)](../../scans/p0496/b007.png)

<a id="page-497"></a>

## Page 472

[Original page](../../scans/p0497.png)

<img class="inline-scan" src="../scans/p0497/i001.png" alt="Original printed text, page 472" width="477" height="63" style="width:5.841em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0497/i002.png" alt="Original printed text, page 472" width="557" height="84" style="width:6.820em;height:auto;vertical-align:-0.257em"> <img class="inline-scan" src="../scans/p0497/i003.png" alt="Original printed text, page 472" width="453" height="63" style="width:5.547em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0497/i004.png" alt="Original printed text, page 472" width="444" height="64" style="width:5.437em;height:auto;vertical-align:-0.037em"> <img class="inline-scan" src="../scans/p0497/i005.png" alt="Original printed text, page 472" width="415" height="85" style="width:5.082em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../scans/p0497/i006.png" alt="Original inline notation, page 472" width="317" height="82" style="width:3.882em;height:auto;vertical-align:-0.257em"> is then determined so that the resulting polynomial of second <img class="inline-scan" src="../scans/p0497/i007.png" alt="Original printed text, page 472" width="579" height="84" style="width:7.090em;height:auto;vertical-align:-0.208em"> <img class="inline-scan" src="../scans/p0497/i008.png" alt="Original printed text, page 472" width="445" height="63" style="width:5.449em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0497/i009.png" alt="Original printed text, page 472" width="522" height="92" style="width:6.392em;height:auto;vertical-align:-0.245em"> <img class="inline-scan" src="../scans/p0497/i010.png" alt="Original printed text, page 472" width="865" height="79" style="width:10.592em;height:auto;vertical-align:-0.208em">

[![Original typesetting on page 472, passage 1](../../scans/p0497/b001.png)](../../scans/p0497/b001.png)

This procedure is continued until <img class="inline-scan" src="../../scans/p0497/i011.png" alt="Original inline notation, page 472" width="84" height="63" style="width:1.029em;height:auto;vertical-align:-0.037em"> points are reached and we obtain the polynomial

[![Original typesetting on page 472, passage 2](../../scans/p0497/b002.png)](../../scans/p0497/b002.png)

Our method of obtaining the coefficients <img class="inline-scan" src="../../scans/p0497/i012.png" alt="Original inline notation, page 472" width="84" height="77" style="width:1.029em;height:auto;vertical-align:-0.220em"> in the expression for <img class="inline-scan" src="../scans/p0497/i013.png" alt="Original inline notation, page 472" width="131" height="84" style="width:1.604em;height:auto;vertical-align:-0.245em">

[![Original typesetting on page 472, passage 3](../../scans/p0497/b003.png)](../../scans/p0497/b003.png)

so as to satisfy these equations, and in this way the interpolation

[![Original typesetting on page 472, passage 4](../../scans/p0497/b004.png)](../../scans/p0497/b004.png)

explicitly in a more elegant manner. The equations for the <img class="inline-scan" src="../../scans/p0497/i014.png" alt="Original inline notation, page 472" width="77" height="70" style="width:0.943em;height:auto;vertical-align:-0.184em"> now become

[![Original typesetting on page 472, passage 5](../../scans/p0497/b005.png)](../../scans/p0497/b005.png)

The solutions may easily be expressed as *successive differences* of <img class="inline-scan" src="../../scans/p0497/i015.png" alt="Original inline notation, page 472" width="65" height="80" style="width:0.796em;height:auto;vertical-align:-0.220em"> Given any sequence (finite or infinite) of terms <img class="inline-scan" src="../scans/p0497/i016.png" alt="Original inline notation, page 472" width="437" height="82" style="width:5.351em;height:auto;vertical-align:-0.269em"> we call the expressions

[![Original typesetting on page 472, passage 6](../../scans/p0497/b006.png)](../../scans/p0497/b006.png)

the *first differences* of the <img class="inline-scan" src="../../scans/p0497/i017.png" alt="Original inline notation, page 472" width="89" height="80" style="width:1.090em;height:auto;vertical-align:-0.269em"> Applying the differencing process again to the sequence of <img class="inline-scan" src="../scans/p0497/i018.png" alt="Original inline notation, page 472" width="124" height="81" style="width:1.518em;height:auto;vertical-align:-0.282em"> we obtain the expressions

[![Original typesetting on page 472, passage 7](../../scans/p0497/b007.png)](../../scans/p0497/b007.png)

<a id="page-498"></a>

## Page 473

[Original page](../../scans/p0498.png)

[![Original typesetting on page 473, passage 1](../../scans/p0498/b001.png)](../../scans/p0498/b001.png)

which are the *second differences* of the <img class="inline-scan" src="../scans/p0498/i001.png" alt="Original inline notation, page 473" width="900" height="81" style="width:11.489em;height:auto;vertical-align:-0.306em"> is defined

[![Original typesetting on page 473, passage 2](../../scans/p0498/b002.png)](../../scans/p0498/b002.png)

it is given by the formula

[![Original typesetting on page 473, passage 3](../../scans/p0498/b003.png)](../../scans/p0498/b003.png)

which follows by a simple inductive argument left to the reader. With this terminology the coefficients <img class="inline-scan" src="../../scans/p0498/i002.png" alt="Original inline notation, page 473" width="79" height="73" style="width:1.009em;height:auto;vertical-align:-0.243em"> can be written in the form

[![Original typesetting on page 473, passage 4](../../scans/p0498/b004.png)](../../scans/p0498/b004.png)

as can be verified by induction. <img class="inline-scan" src="../../scans/p0498/i003.png" alt="Original inline notation, page 473" width="22" height="37" style="width:0.281em;height:auto;vertical-align:0.294em">

[![Original typesetting on page 473, passage 5](../../scans/p0498/b005.png)](../../scans/p0498/b005.png)

<img class="inline-scan" src="../scans/p0498/i004.png" alt="Original printed text, page 473" width="821" height="71" style="width:11.195em;height:auto;vertical-align:-0.232em"> <img class="inline-scan" src="../scans/p0498/i005.png" alt="Original printed text, page 473" width="725" height="85" style="width:9.886em;height:auto;vertical-align:-0.341em">

[![Original typesetting on page 473, passage 6](../../scans/p0498/b006.png)](../../scans/p0498/b006.png)

<img class="inline-scan" src="../scans/p0498/i006.png" alt="Original inline notation, page 473" width="460" height="81" style="width:5.872em;height:auto;vertical-align:-0.306em"> are the values of a function <img class="inline-scan" src="../../scans/p0498/i007.png" alt="Original inline notation, page 473" width="139" height="80" style="width:1.774em;height:auto;vertical-align:-0.268em"> at the points <img class="inline-scan" src="../scans/p0498/i008.png" alt="Original inline notation, page 473" width="457" height="68" style="width:5.834em;height:auto;vertical-align:-0.332em"> <img class="inline-scan" src="../../scans/p0498/i009.png" alt="Original inline notation, page 473" width="380" height="79" style="width:4.851em;height:auto;vertical-align:-0.319em"> continuous derivatives through the <img class="inline-scan" src="../../scans/p0498/i010.png" alt="Original inline notation, page 473" width="106" height="56" style="width:1.353em;height:auto;vertical-align:0.013em"> order, then <img class="inline-scan" src="../scans/p0498/i011.png" alt="Original inline notation, page 473" width="394" height="82" style="width:5.030em;height:auto;vertical-align:-0.268em">

[![Original typesetting on page 473, passage 7](../../scans/p0498/b007.png)](../../scans/p0498/b007.png)

<img class="inline-scan" src="../../scans/p0498/i012.png" alt="Original inline notation, page 473" width="21" height="29" style="width:0.286em;height:auto;vertical-align:0.232em"> We have to verify that the values <img class="inline-scan" src="../../scans/p0498/i013.png" alt="Original inline notation, page 473" width="76" height="69" style="width:1.036em;height:auto;vertical-align:-0.245em"> given by <img class="inline-scan" src="../../scans/p0498/i014.png" alt="Original inline notation, page 473" width="112" height="63" style="width:1.527em;height:auto;vertical-align:-0.150em"> satisfy the equations <img class="inline-scan" src="../../scans/p0498/i015.png" alt="Original inline notation, page 473" width="138" height="64" style="width:1.882em;height:auto;vertical-align:-0.136em">

[![Original typesetting on page 473, passage 8](../../scans/p0498/b008.png)](../../scans/p0498/b008.png)

<a id="page-499"></a>

## Page 474

[Original page](../../scans/p0499.png)

[![Original typesetting on page 474, passage 1](../../scans/p0499/b001.png)](../../scans/p0499/b001.png)

Since also

[![Original typesetting on page 474, passage 2](../../scans/p0499/b002.png)](../../scans/p0499/b002.png)

to zero.

We note that the construction of the interpolation polynomial is <img class="inline-scan" src="../scans/p0499/i001.png" alt="Original printed text, page 474" width="516" height="85" style="width:6.071em;height:auto;vertical-align:-0.271em"> <img class="inline-scan" src="../scans/p0499/i002.png" alt="Original printed text, page 474" width="491" height="62" style="width:5.776em;height:auto;vertical-align:-0.165em"> <img class="inline-scan" src="../scans/p0499/i003.png" alt="Original printed text, page 474" width="529" height="84" style="width:6.224em;height:auto;vertical-align:-0.282em"> <img class="inline-scan" src="../scans/p0499/i004.png" alt="Original printed text, page 474" width="876" height="80" style="width:10.306em;height:auto;vertical-align:-0.235em"> coincide, and corresponding values <img class="inline-scan" src="../scans/p0499/i005.png" alt="Original inline notation, page 474" width="594" height="91" style="width:6.988em;height:auto;vertical-align:-0.282em"> are preassigned

[![Original typesetting on page 474, passage 3](../../scans/p0499/b003.png)](../../scans/p0499/b003.png)

### A.II.3 The Estimate of the Remainder {#chapter-05-s15}

For the foregoing considerations it did not matter how the values <img class="inline-scan" src="../scans/p0499/i006.png" alt="Original inline notation, page 474" width="457" height="79" style="width:5.376em;height:auto;vertical-align:-0.188em"> were originally given. For instance, if these values were obtained from physical observations, the problem of constructing the interpolation polynomial could still be completely solved, giving us then in <img class="inline-scan" src="../../scans/p0499/i007.png" alt="Original inline notation, page 474" width="142" height="83" style="width:1.671em;height:auto;vertical-align:-0.212em"> a simple smooth function defined for all <img class="inline-scan" src="../../scans/p0499/i008.png" alt="Original inline notation, page 474" width="42" height="39" style="width:0.494em;height:auto;vertical-align:0.024em"> and taking the observed values at the given points, which can be used to "predict" approximate values for <img class="inline-scan" src="../../scans/p0499/i009.png" alt="Original inline notation, page 474" width="152" height="85" style="width:1.788em;height:auto;vertical-align:-0.259em"> at other <img class="inline-scan" src="../../scans/p0499/i010.png" alt="Original inline notation, page 474" width="59" height="42" style="width:0.694em;height:auto;vertical-align:0.000em"> However, if the <img class="inline-scan" src="../../scans/p0499/i011.png" alt="Original inline notation, page 474" width="460" height="85" style="width:5.412em;height:auto;vertical-align:-0.247em">

[![Original typesetting on page 474, passage 4](../../scans/p0499/b004.png)](../../scans/p0499/b004.png)

for intermediate values <img class="inline-scan" src="../../scans/p0499/i012.png" alt="Original inline notation, page 474" width="60" height="53" style="width:0.706em;height:auto;vertical-align:-0.153em"> we have to face the new problem of estimating

[![Original typesetting on page 474, passage 5](../../scans/p0499/b005.png)](../../scans/p0499/b005.png)

able to say more, we must make further assumptions on the behavior

<a id="page-500"></a>

## Page 475

[Original page](../../scans/p0500.png)

of the <img class="inline-scan" src="../../scans/p0500/i001.png" alt="Original inline notation, page 475" width="472" height="86" style="width:5.780em;height:auto;vertical-align:-0.294em"> which affect the remainder <img class="inline-scan" src="../../scans/p0500/i002.png" alt="Original inline notation, page 475" width="171" height="79" style="width:2.094em;height:auto;vertical-align:-0.220em"> We will therefore assume that in the interval under consideration <img class="inline-scan" src="../../scans/p0500/i003.png" alt="Original inline notation, page 475" width="151" height="85" style="width:1.849em;height:auto;vertical-align:-0.294em"> has continuous

[![Original typesetting on page 475, passage 1](../../scans/p0500/b001.png)](../../scans/p0500/b001.png)

vanishes at the <img class="inline-scan" src="../scans/p0500/i004.png" alt="Original inline notation, page 475" width="897" height="84" style="width:10.984em;height:auto;vertical-align:-0.282em"> Choose now any value <img class="inline-scan" src="../../scans/p0500/i005.png" alt="Original inline notation, page 475" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em">

[![Original typesetting on page 475, passage 2](../../scans/p0500/b002.png)](../../scans/p0500/b002.png)

that is,

[![Original typesetting on page 475, passage 3](../../scans/p0500/b003.png)](../../scans/p0500/b003.png)

Then there are <img class="inline-scan" src="../../scans/p0500/i006.png" alt="Original inline notation, page 475" width="206" height="70" style="width:2.522em;height:auto;vertical-align:-0.110em"> points at which <img class="inline-scan" src="../../scans/p0500/i007.png" alt="Original inline notation, page 475" width="153" height="78" style="width:1.873em;height:auto;vertical-align:-0.184em"> vanishes. We apply the generalized Rolle's theorem used earlier to <img class="inline-scan" src="../../scans/p0500/i008.png" alt="Original inline notation, page 475" width="183" height="78" style="width:2.241em;height:auto;vertical-align:-0.208em"> by this we know there is a value <img class="inline-scan" src="../../scans/p0500/i009.png" alt="Original inline notation, page 475" width="214" height="71" style="width:2.620em;height:auto;vertical-align:-0.110em"> between the largest and the smallest of the values

[![Original typesetting on page 475, passage 4](../../scans/p0500/b004.png)](../../scans/p0500/b004.png)

<img class="inline-scan" src="../scans/p0500/i010.png" alt="Original inline notation, page 475" width="448" height="84" style="width:5.486em;height:auto;vertical-align:-0.257em"> polynomial of <img class="inline-scan" src="../../scans/p0500/i011.png" alt="Original inline notation, page 475" width="113" height="62" style="width:1.384em;height:auto;vertical-align:-0.012em"> order, has an identically vanishing

[![Original typesetting on page 475, passage 5](../../scans/p0500/b005.png)](../../scans/p0500/b005.png)

<img class="inline-scan" src="../scans/p0500/i012.png" alt="Original inline notation, page 475" width="446" height="84" style="width:5.461em;height:auto;vertical-align:-0.282em"> and depending in some manner on <img class="inline-scan" src="../../scans/p0500/i013.png" alt="Original inline notation, page 475" width="60" height="57" style="width:0.735em;height:auto;vertical-align:-0.171em"> We now use the <img class="inline-scan" src="../scans/p0500/i014.png" alt="Original printed text, page 475" width="794" height="86" style="width:9.722em;height:auto;vertical-align:-0.294em"> <img class="inline-scan" src="../scans/p0500/i015.png" alt="Original printed text, page 475" width="795" height="85" style="width:9.735em;height:auto;vertical-align:-0.269em"> <img class="inline-scan" src="../scans/p0500/i016.png" alt="Original printed text, page 475" width="828" height="86" style="width:10.139em;height:auto;vertical-align:-0.282em">

[![Original typesetting on page 475, passage 6](../../scans/p0500/b006.png)](../../scans/p0500/b006.png)

Thus the general problem of interpolation for a given function <img class="inline-scan" src="../../scans/p0500/i017.png" alt="Original inline notation, page 475" width="149" height="79" style="width:1.824em;height:auto;vertical-align:-0.208em">

[![Original typesetting on page 475, passage 7](../../scans/p0500/b007.png)](../../scans/p0500/b007.png)

<img class="inline-scan" src="../scans/p0500/i018.png" alt="Original printed text, page 475" width="629" height="77" style="width:7.702em;height:auto;vertical-align:-0.196em"> <img class="inline-scan" src="../scans/p0500/i019.png" alt="Original printed text, page 475" width="989" height="85" style="width:12.110em;height:auto;vertical-align:-0.269em"> <img class="inline-scan" src="../scans/p0500/i020.png" alt="Original printed text, page 475" width="809" height="63" style="width:9.906em;height:auto;vertical-align:0.012em">

[![Original typesetting on page 475, passage 8](../../scans/p0500/b008.png)](../../scans/p0500/b008.png)

with a suitable number <img class="inline-scan" src="../../scans/p0500/i021.png" alt="Original inline notation, page 475" width="36" height="71" style="width:0.441em;height:auto;vertical-align:-0.110em"> between the largest and smallest of the values

[![Original typesetting on page 475, passage 9](../../scans/p0500/b009.png)](../../scans/p0500/b009.png)

<a id="page-501"></a>

## Page 476

[Original page](../../scans/p0501.png)

[![Original typesetting on page 476, passage 1](../../scans/p0501/b001.png)](../../scans/p0501/b001.png)

<img class="inline-scan" src="../scans/p0501/i001.png" alt="Original printed text, page 476" width="511" height="77" style="width:6.012em;height:auto;vertical-align:-0.188em"> <img class="inline-scan" src="../scans/p0501/i002.png" alt="Original printed text, page 476" width="616" height="79" style="width:7.247em;height:auto;vertical-align:-0.200em"> <img class="inline-scan" src="../scans/p0501/i003.png" alt="Original printed text, page 476" width="444" height="63" style="width:5.224em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0501/i004.png" alt="Original printed text, page 476" width="462" height="80" style="width:5.435em;height:auto;vertical-align:-0.224em"> <img class="inline-scan" src="../scans/p0501/i005.png" alt="Original printed text, page 476" width="369" height="84" style="width:4.341em;height:auto;vertical-align:-0.282em">

[![Original typesetting on page 476, passage 2](../../scans/p0501/b002.png)](../../scans/p0501/b002.png)

<img class="inline-scan" src="../scans/p0501/i006.png" alt="Original inline notation, page 476" width="264" height="72" style="width:3.106em;height:auto;vertical-align:-0.106em"> lies between the smallest and largest of the values <img class="inline-scan" src="../scans/p0501/i007.png" alt="Original inline notation, page 476" width="509" height="59" style="width:5.988em;height:auto;vertical-align:-0.200em"> Similar representations exist for <img class="inline-scan" src="../scans/p0501/i008.png" alt="Original inline notation, page 476" width="695" height="77" style="width:8.176em;height:auto;vertical-align:-0.188em"> Thus we recognize that if the points <img class="inline-scan" src="../../scans/p0501/i009.png" alt="Original inline notation, page 476" width="494" height="59" style="width:5.812em;height:auto;vertical-align:-0.200em"> are tending together to one and the same point, perhaps the origin, then our interpolation formula <img class="inline-scan" src="../../scans/p0501/i010.png" alt="Original inline notation, page 476" width="132" height="79" style="width:1.553em;height:auto;vertical-align:-0.200em"> goes term for term into the Taylor formula <img class="inline-scan" src="../../scans/p0501/i011.png" alt="Original inline notation, page 476" width="486" height="84" style="width:5.718em;height:auto;vertical-align:-0.282em"> with the Lagrange form <img class="inline-scan" src="../../scans/p0501/i012.png" alt="Original inline notation, page 476" width="408" height="85" style="width:4.800em;height:auto;vertical-align:-0.271em"> of the remainder. The Taylor formula can thus be considered a limiting case of the Newton interpolation formula.

This formula enables us to give precise meaning to an expression commonly used in geometry. The osculating parabola which meets

[![Original typesetting on page 476, passage 3](../../scans/p0501/b003.png)](../../scans/p0501/b003.png)

points in common with the curve, and then draw these points together. Analytically, this just corresponds to the transition from the interpolating to the Taylor polynomial. In the same fashion we can characterize the osculation of arbitrary curves. For example, the circle of curvature is that circle which has three consecutive points in common with the given curve.

The interpolation formula can be expected to give the values of a function whose values at some definite points are known, with a high degree of accuracy *between* these points (both <img class="inline-scan" src="../../scans/p0501/i013.png" alt="Original inline notation, page 476" width="326" height="87" style="width:3.835em;height:auto;vertical-align:-0.259em"> and the <img class="inline-scan" src="../scans/p0501/i014.png" alt="Original printed text, page 476" width="590" height="78" style="width:6.941em;height:auto;vertical-align:-0.224em"> <img class="inline-scan" src="../scans/p0501/i015.png" alt="Original printed text, page 476" width="475" height="78" style="width:5.588em;height:auto;vertical-align:-0.200em"> <img class="inline-scan" src="../scans/p0501/i016.png" alt="Original printed text, page 476" width="527" height="62" style="width:6.200em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0501/i017.png" alt="Original printed text, page 476" width="819" height="64" style="width:9.635em;height:auto;vertical-align:-0.012em"> the points <img class="inline-scan" src="../scans/p0501/i018.png" alt="Original inline notation, page 476" width="498" height="57" style="width:5.859em;height:auto;vertical-align:-0.200em"> we speak of *extrapolation.* By means of such an extrapolation we shall obtain good agreement provided the point <img class="inline-scan" src="../../scans/p0501/i019.png" alt="Original inline notation, page 476" width="41" height="38" style="width:0.482em;height:auto;vertical-align:0.047em"> is sufficiently near the given points. The Taylor formula corresponds in a sense to *complete extrapolation;* in general, it is suitable for use only in a neighborhood of a point.

### A.II.4 The Lagrange Interpolation Formula {#chapter-05-s16}

[![Original typesetting on page 476, passage 4](../../scans/p0501/b004.png)](../../scans/p0501/b004.png)

In closing, we solve the interpolation problem by a somewhat different formula, due to Lagrange, and differing from Newton's interpolation formula insofar as each individual term contains only one of

<a id="page-502"></a>

## Page 477

[Original page](../../scans/p0502.png)

[![Original typesetting on page 477, passage 1](../../scans/p0502/b001.png)](../../scans/p0502/b001.png)

corresponding to the given points <img class="inline-scan" src="../../scans/p0502/i001.png" alt="Original inline notation, page 477" width="87" height="58" style="width:1.024em;height:auto;vertical-align:-0.188em"> Differentiating by the product rule and substituting then successively for <img class="inline-scan" src="../../scans/p0502/i002.png" alt="Original inline notation, page 477" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.035em"> the values <img class="inline-scan" src="../scans/p0502/i003.png" alt="Original inline notation, page 477" width="517" height="59" style="width:6.082em;height:auto;vertical-align:-0.212em"> obtain the relations

[![Original typesetting on page 477, passage 2](../../scans/p0502/b002.png)](../../scans/p0502/b002.png)

We note that

[![Original typesetting on page 477, passage 3](../../scans/p0502/b003.png)](../../scans/p0502/b003.png)

<img class="inline-scan" src="../scans/p0502/i004.png" alt="Original printed text, page 477" width="551" height="85" style="width:6.482em;height:auto;vertical-align:-0.247em"> <img class="inline-scan" src="../scans/p0502/i005.png" alt="Original printed text, page 477" width="485" height="84" style="width:5.706em;height:auto;vertical-align:-0.235em"> <img class="inline-scan" src="../scans/p0502/i006.png" alt="Original printed text, page 477" width="466" height="84" style="width:5.482em;height:auto;vertical-align:-0.247em"> <img class="inline-scan" src="../scans/p0502/i007.png" alt="Original printed text, page 477" width="607" height="84" style="width:7.141em;height:auto;vertical-align:-0.259em"> <img class="inline-scan" src="../scans/p0502/i008.png" alt="Original printed text, page 477" width="272" height="75" style="width:3.200em;height:auto;vertical-align:-0.153em"> and at the remaining points <img class="inline-scan" src="../../scans/p0502/i009.png" alt="Original inline notation, page 477" width="88" height="60" style="width:1.035em;height:auto;vertical-align:-0.224em"> the value <img class="inline-scan" src="../../scans/p0502/i010.png" alt="Original inline notation, page 477" width="70" height="70" style="width:0.824em;height:auto;vertical-align:-0.165em"> then it is immediately clear that the expression

[![Original typesetting on page 477, passage 4](../../scans/p0502/b004.png)](../../scans/p0502/b004.png)

is the desired interpolation polynomial. This is the *interpolation*

*formula of Lagrange.*

### [![Problems](../../scans/p0502/b005.png)](../../scans/p0502/b005.png) {#chapter-05-s17}

[![Original typesetting on page 477, passage 6](../../scans/p0502/b006.png)](../../scans/p0502/b006.png)

<img class="inline-scan" src="../../scans/p0502/i011.png" alt="Original inline notation, page 477" width="54" height="56" style="width:0.635em;height:auto;vertical-align:0.000em"> Give the complete formal derivation of the remainder formula <img class="inline-scan" src="../../scans/p0502/i012.png" alt="Original inline notation, page 477" width="143" height="70" style="width:1.682em;height:auto;vertical-align:-0.176em"> <img class="inline-scan" src="../scans/p0502/i013.png" alt="Original inline notation, page 477" width="221" height="77" style="width:2.600em;height:auto;vertical-align:-0.247em"> using mathematical induction.

<img class="inline-scan" src="../../scans/p0502/i014.png" alt="Original inline notation, page 477" width="174" height="86" style="width:2.356em;height:auto;vertical-align:-0.190em"> *Variant of Proof of Taylor's Theorem)*

[![Original typesetting on page 477, passage 7](../../scans/p0502/b007.png)](../../scans/p0502/b007.png)

<a id="page-503"></a>

## Page 478

[Original page](../../scans/p0503.png)

[![Original typesetting on page 478, passage 1](../../scans/p0503/b001.png)](../../scans/p0503/b001.png)

<img class="inline-scan" src="../scans/p0503/i001.png" alt="Original inline notation, page 478" width="364" height="81" style="width:4.748em;height:auto;vertical-align:-0.274em"> have a continuous derivative in the interval <img class="inline-scan" src="../scans/p0503/i002.png" alt="Original inline notation, page 478" width="522" height="68" style="width:6.809em;height:auto;vertical-align:-0.183em">

[![Original typesetting on page 478, passage 2](../../scans/p0503/b002.png)](../../scans/p0503/b002.png)

<img class="inline-scan" src="../../scans/p0503/i003.png" alt="Original inline notation, page 478" width="58" height="55" style="width:0.757em;height:auto;vertical-align:-0.026em"> Integrate by parts the formula

[![Original typesetting on page 478, passage 3](../../scans/p0503/b003.png)](../../scans/p0503/b003.png)

and so obtain

[![Original typesetting on page 478, passage 4](../../scans/p0503/b004.png)](../../scans/p0503/b004.png)

<img class="inline-scan" src="../../scans/p0503/i004.png" alt="Original inline notation, page 478" width="53" height="55" style="width:0.691em;height:auto;vertical-align:-0.026em"> Find the first four <img class="inline-scan" src="../../scans/p0503/i005.png" alt="Original inline notation, page 478" width="122" height="40" style="width:1.591em;height:auto;vertical-align:-0.026em"> vanishing terms of the Taylor series for the

[![Original typesetting on page 478, passage 5](../../scans/p0503/b005.png)](../../scans/p0503/b005.png)

<img class="inline-scan" src="../scans/p0503/i006.png" alt="Original printed text, page 478" width="1098" height="79" style="width:14.322em;height:auto;vertical-align:-0.300em">

<img class="inline-scan" src="../../scans/p0503/i007.png" alt="Original inline notation, page 478" width="89" height="56" style="width:1.161em;height:auto;vertical-align:-0.026em"> Find the first three <img class="inline-scan" src="../../scans/p0503/i008.png" alt="Original inline notation, page 478" width="122" height="39" style="width:1.591em;height:auto;vertical-align:-0.013em"> vanishing terms of the Taylor series for <img class="inline-scan" src="../../scans/p0503/i009.png" alt="Original inline notation, page 478" width="176" height="63" style="width:2.296em;height:auto;vertical-align:-0.013em"> <img class="inline-scan" src="../scans/p0503/i010.png" alt="Original printed text, page 478" width="677" height="79" style="width:8.830em;height:auto;vertical-align:-0.287em"> <img class="inline-scan" src="../scans/p0503/i011.png" alt="Original printed text, page 478" width="394" height="79" style="width:5.139em;height:auto;vertical-align:-0.287em"> <img class="inline-scan" src="../scans/p0503/i012.png" alt="Original printed text, page 478" width="500" height="79" style="width:6.522em;height:auto;vertical-align:-0.287em"> <img class="inline-scan" src="../scans/p0503/i013.png" alt="Original printed text, page 478" width="421" height="81" style="width:5.491em;height:auto;vertical-align:-0.300em"> <img class="inline-scan" src="../scans/p0503/i014.png" alt="Original printed text, page 478" width="386" height="78" style="width:5.035em;height:auto;vertical-align:-0.248em"> itself. Justify this procedure.

[![Original typesetting on page 478, passage 6](../../scans/p0503/b006.png)](../../scans/p0503/b006.png)

justify the procedure.

<a id="page-504"></a>

## Page 479

[Original page](../../scans/p0504.png)

[![Original typesetting on page 479, passage 1](../../scans/p0504/b001.png)](../../scans/p0504/b001.png)

Taylor series for <img class="inline-scan" src="../../scans/p0504/i001.png" alt="Original inline notation, page 479" width="181" height="51" style="width:2.335em;height:auto;vertical-align:-0.116em"> and justify the procedure.

<img class="inline-scan" src="../../scans/p0504/i002.png" alt="Original inline notation, page 479" width="91" height="57" style="width:1.174em;height:auto;vertical-align:0.000em"> Find the Taylor series for <img class="inline-scan" src="../../scans/p0504/i003.png" alt="Original inline notation, page 479" width="361" height="74" style="width:4.658em;height:auto;vertical-align:-0.181em"> Compare Section <img class="inline-scan" src="../scans/p0504/i004.png" alt="Original inline notation, page 479" width="483" height="68" style="width:6.232em;height:auto;vertical-align:-0.181em">

[![Original typesetting on page 479, passage 2](../../scans/p0504/b002.png)](../../scans/p0504/b002.png)

of the elliptic integral

[![Original typesetting on page 479, passage 3](../../scans/p0504/b003.png)](../../scans/p0504/b003.png)

Find the Taylor expansion of <img class="inline-scan" src="../../scans/p0504/i005.png" alt="Original inline notation, page 479" width="119" height="72" style="width:1.535em;height:auto;vertical-align:-0.168em"> to the term of degree <img class="inline-scan" src="../../scans/p0504/i006.png" alt="Original inline notation, page 479" width="52" height="56" style="width:0.671em;height:auto;vertical-align:-0.026em">

<img class="inline-scan" src="../../scans/p0504/i007.png" alt="Original inline notation, page 479" width="92" height="56" style="width:1.187em;height:auto;vertical-align:0.000em"> Evaluate the following limits:

[![Original typesetting on page 479, passage 4](../../scans/p0504/b004.png)](../../scans/p0504/b004.png)

<a id="page-505"></a>

## Page 480

[Original page](../../scans/p0505.png)

<img class="inline-scan" src="../scans/p0505/i001.png" alt="Original printed text, page 480" width="936" height="80" style="width:12.077em;height:auto;vertical-align:-0.323em"> <img class="inline-scan" src="../scans/p0505/i002.png" alt="Original printed text, page 480" width="812" height="81" style="width:10.477em;height:auto;vertical-align:-0.310em"> <img class="inline-scan" src="../scans/p0505/i003.png" alt="Original printed text, page 480" width="648" height="59" style="width:8.361em;height:auto;vertical-align:-0.039em">

[![Original typesetting on page 480, passage 1](../../scans/p0505/b001.png)](../../scans/p0505/b001.png)

<img class="inline-scan" src="../../scans/p0505/i004.png" alt="Original inline notation, page 480" width="191" height="58" style="width:2.465em;height:auto;vertical-align:-0.013em"> is a circle which touches a given curve at a point <img class="inline-scan" src="../../scans/p0505/i005.png" alt="Original inline notation, page 480" width="54" height="54" style="width:0.697em;height:auto;vertical-align:-0.013em"> and passes through a neighboring point <img class="inline-scan" src="../../scans/p0505/i006.png" alt="Original inline notation, page 480" width="53" height="66" style="width:0.684em;height:auto;vertical-align:-0.155em"> of the curve. Show that the limit of the circle <img class="inline-scan" src="../scans/p0505/i007.png" alt="Original printed text, page 480" width="468" height="69" style="width:6.039em;height:auto;vertical-align:-0.181em"> <img class="inline-scan" src="../scans/p0505/i008.png" alt="Original printed text, page 480" width="394" height="58" style="width:5.084em;height:auto;vertical-align:-0.026em"> <img class="inline-scan" src="../scans/p0505/i009.png" alt="Original printed text, page 480" width="410" height="58" style="width:5.290em;height:auto;vertical-align:-0.039em"> <img class="inline-scan" src="../scans/p0505/i010.png" alt="Original printed text, page 480" width="477" height="57" style="width:6.155em;height:auto;vertical-align:-0.026em">

<img class="inline-scan" src="../../scans/p0505/i011.png" alt="Original inline notation, page 480" width="91" height="58" style="width:1.174em;height:auto;vertical-align:-0.026em"> Show that the order of contact of a curve and its osculating circle is at least three at points where the radius of curvature is a maximum or minimum.

<img class="inline-scan" src="../../scans/p0505/i012.png" alt="Original inline notation, page 480" width="90" height="57" style="width:1.161em;height:auto;vertical-align:-0.013em"> Show that the osculating circle at a point where the radius of curvature is a maximum or minimum does not cross the curve unless the contact is of higher than third order.

<img class="inline-scan" src="../../scans/p0505/i013.png" alt="Original inline notation, page 480" width="90" height="57" style="width:1.161em;height:auto;vertical-align:-0.026em"> Find the maxima and minima of the following functions:

[![Original typesetting on page 480, passage 2](../../scans/p0505/b002.png)](../../scans/p0505/b002.png)

<img class="inline-scan" src="../scans/p0505/i014.png" alt="Original inline notation, page 480" width="474" height="80" style="width:6.116em;height:auto;vertical-align:-0.323em"> continuous on the interval <img class="inline-scan" src="../scans/p0505/i015.png" alt="Original inline notation, page 480" width="317" height="68" style="width:4.090em;height:auto;vertical-align:-0.155em">

[![Original typesetting on page 480, passage 3](../../scans/p0505/b003.png)](../../scans/p0505/b003.png)

<img class="inline-scan" src="../../scans/p0505/i016.png" alt="Original inline notation, page 480" width="58" height="55" style="width:0.748em;height:auto;vertical-align:-0.039em"> Prove that the function <img class="inline-scan" src="../../scans/p0505/i017.png" alt="Original inline notation, page 480" width="611" height="75" style="width:7.884em;height:auto;vertical-align:-0.181em"> is continuous at <img class="inline-scan" src="../../scans/p0505/i018.png" alt="Original inline notation, page 480" width="211" height="57" style="width:2.723em;height:auto;vertical-align:0.000em">
