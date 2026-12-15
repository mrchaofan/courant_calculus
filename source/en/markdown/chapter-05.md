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

[![Original typesetting, page 441](../scans/reflow-bands/p0466/b001-0.png)](../scans/reflow-bands/p0466/b001-0.png)

is valid for <img class="inline-scan" src="../scans/reflow-bands/p0466/b001-1.png" alt="Printed notation, page 441" width="242" height="78" style="width:2.875em;height:auto;vertical-align:-0.195em"> and any exponent <img class="inline-scan" src="../scans/reflow-bands/p0466/b001-2.png" alt="Printed notation, page 441" width="64" height="43" style="width:0.760em;height:auto;vertical-align:-0.029em">

To explain the precise meaning of such expansions, we consider the polynomial of order <img class="inline-scan" src="../scans/reflow-bands/p0466/b002-0.png" alt="Printed notation, page 441" width="39" height="42" style="width:0.463em;height:auto;vertical-align:-0.017em"> formed as the sum of the first <img class="inline-scan" src="../scans/reflow-bands/p0466/b002-1.png" alt="Printed notation, page 441" width="202" height="70" style="width:2.400em;height:auto;vertical-align:-0.112em"> terms of the series, <i>the</i> <img class="inline-scan" src="../scans/reflow-inline/p0466/i001-2.png" alt="Original inline notation, page 441" width="109" height="63" style="width:1.308em;height:auto;vertical-align:-0.036em"> *''partial sum,"*

[![Original typesetting on page 441, passage 3](../../scans/p0466/b003.png)](../../scans/p0466/b003.png)

The formula

[![Original typesetting, page 441](../scans/reflow-bands/p0466/b004-0.png)](../scans/reflow-bands/p0466/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0466/b004-1.png" alt="Printed notation, page 441" width="464" height="79" style="width:5.513em;height:auto;vertical-align:-0.219em"> at each point <img class="inline-scan" src="../scans/reflow-bands/p0466/b004-2.png" alt="Printed notation, page 441" width="41" height="40" style="width:0.487em;height:auto;vertical-align:0.007em"> in the interval <img class="inline-scan" src="../scans/reflow-bands/p0466/b004-3.png" alt="Printed notation, page 441" width="269" height="78" style="width:3.196em;height:auto;vertical-align:-0.207em"> The infinite series is then said to <em>converge</em> to <img class="inline-scan" src="../scans/reflow-bands/p0466/b004-4.png" alt="Printed notation, page 441" width="151" height="81" style="width:1.794em;height:auto;vertical-align:-0.231em"> in the <img class="inline-scan" src="../scans/reflow-bands/p0466/b004-5.png" alt="Printed notation, page 441" width="568" height="79" style="width:6.749em;height:auto;vertical-align:-0.207em"> The difference

[![Original typesetting, page 441](../scans/reflow-bands/p0466/b004-6.png)](../scans/reflow-bands/p0466/b004-6.png)

the *"remainder"* of the series, measures the precision with which <img class="inline-scan" src="../../scans/p0466/i002.png" alt="Original inline notation, page 441" width="149" height="78" style="width:1.770em;height:auto;vertical-align:-0.214em"> is approximated by the polynomial <img class="inline-scan" src="../scans/p0466/i003.png" alt="Original inline notation, page 441" width="359" height="79" style="width:4.265em;height:auto;vertical-align:-0.202em"> For example,

[![Original typesetting on page 441, passage 5](../../scans/p0466/b005.png)](../../scans/p0466/b005.png)

is a task of both theoretical and practical importance.

In this chapter we are concerned with such expansions for a wide class of functions, including all the "elementary" transcendental functions. It is a striking fact that in these expansions of transcendental functions the coefficients are elegant expressions in terms of integers. The approach to these expansions will be by *Taylor's theorem;* later in Chapter <img class="inline-scan" src="../scans/reflow-bands/p0466/b006-0.png" alt="Printed notation, page 441" width="38" height="61" style="width:0.451em;height:auto;vertical-align:-0.017em"> we shall discuss a different approach by a direct study of power series.

It should be emphasized that often just as for the. geometrical series of <img class="inline-scan" src="../scans/reflow-inline/p0466/i004-2.png" alt="Original inline notation, page 441" width="311" height="84" style="width:3.695em;height:auto;vertical-align:-0.261em"> the infinite expansion is not valid outside some interval

<a id="page-467"></a>

## Page 442

[Original page](../../scans/p0467.png)

for <img class="inline-scan" src="../scans/reflow-bands/p0467/b001-0.png" alt="Printed notation, page 442" width="219" height="79" style="width:2.551em;height:auto;vertical-align:-0.203em"> the case of the geometrical series, the interval <img class="inline-scan" src="../scans/reflow-bands/p0467/b001-1.png" alt="Printed notation, page 442" width="263" height="82" style="width:3.064em;height:auto;vertical-align:-0.226em"> even though the function represented by the series is well defined outside this interval.

### 5.2 Expansion of the Logarithm and the Inverse Tangent {#chapter-05-s2}

<img class="inline-scan" src="../scans/reflow-bands/p0467/b002-0.png" alt="Printed notation, page 442" width="237" height="62" style="width:2.788em;height:auto;vertical-align:-0.027em"> <em>Logarithm</em>

As simple examples we first derive expansions of the logarithmic and the inverse tangent functions by integration, from the geometric series

[![Original typesetting, page 442](../scans/reflow-bands/p0467/b003-0.png)](../scans/reflow-bands/p0467/b003-0.png)

We substitute this sum for the integrand in the formula

[![Original typesetting on page 442, passage 4](../../scans/p0467/b004.png)](../../scans/p0467/b004.png)

and integrate term by term, obtaining for <img class="inline-scan" src="../../scans/p0467/i001.png" alt="Original inline notation, page 442" width="200" height="69" style="width:2.330em;height:auto;vertical-align:-0.105em">

[![Original typesetting, page 442](../scans/reflow-bands/p0467/b005-0.png)](../scans/reflow-bands/p0467/b005-0.png)

mated by the polynomial of <img class="inline-scan" src="../scans/reflow-bands/p0467/b005-1.png" alt="Printed notation, page 442" width="114" height="65" style="width:1.328em;height:auto;vertical-align:-0.040em"> degree,

[![Original typesetting, page 442](../scans/reflow-bands/p0467/b005-2.png)](../scans/reflow-bands/p0467/b005-2.png)

and the remainder <img class="inline-scan" src="../../scans/p0467/i002.png" alt="Original inline notation, page 442" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.198em"> indicates the "error" of this approximation.

To appraise the accuracy of this approximation we estimate the remainder <img class="inline-scan" src="../scans/reflow-inline/p0467/i003-2.png" alt="Original inline notation, page 442" width="112" height="96" style="width:1.305em;height:auto;vertical-align:-0.256em"> If we at first suppose that <img class="inline-scan" src="../../scans/p0467/i004.png" alt="Original inline notation, page 442" width="465" height="75" style="width:5.417em;height:auto;vertical-align:-0.163em"> then in the

[![Original typesetting, page 442](../scans/reflow-bands/p0467/b006-0.png)](../scans/reflow-bands/p0467/b006-0.png)

nowhere exceeds <img class="inline-scan" src="../scans/reflow-bands/p0467/b006-1.png" alt="Printed notation, page 442" width="527" height="80" style="width:6.140em;height:auto;vertical-align:-0.214em"> Thus

[![Original typesetting, page 442](../scans/reflow-bands/p0467/b006-2.png)](../scans/reflow-bands/p0467/b006-2.png)

hence for every value of <img class="inline-scan" src="../scans/reflow-bands/p0467/b006-3.png" alt="Printed notation, page 442" width="43" height="40" style="width:0.501em;height:auto;vertical-align:0.042em"> in the <em>closed</em> interval <img class="inline-scan" src="../scans/reflow-bands/p0467/b006-4.png" alt="Printed notation, page 442" width="449" height="77" style="width:5.231em;height:auto;vertical-align:-0.180em"> including <img class="inline-scan" src="../../scans/p0467/i005.png" alt="Original inline notation, page 442" width="280" height="59" style="width:3.262em;height:auto;vertical-align:0.035em"> this remainder can be made as small as we wish by choosing <img class="inline-scan" src="../../scans/p0467/i006.png" alt="Original inline notation, page 442" width="39" height="40" style="width:0.454em;height:auto;vertical-align:0.012em">

<a id="page-468"></a>

## Page 443

[Original page](../../scans/p0468.png)

large enough <img class="inline-scan" src="../scans/reflow-bands/p0468/b001-0.png" alt="Printed notation, page 443" width="849" height="87" style="width:10.291em;height:auto;vertical-align:-0.284em"> the end point <img class="inline-scan" src="../scans/reflow-bands/p0468/b001-1.png" alt="Printed notation, page 443" width="203" height="62" style="width:2.461em;height:auto;vertical-align:-0.017em"> must be omitted; we have to restrict <img class="inline-scan" src="../scans/reflow-bands/p0468/b001-2.png" alt="Printed notation, page 443" width="45" height="40" style="width:0.545em;height:auto;vertical-align:0.019em"> to the half-open interval <img class="inline-scan" src="../scans/reflow-bands/p0468/b001-3.png" alt="Printed notation, page 443" width="405" height="77" style="width:4.909em;height:auto;vertical-align:-0.199em"> the integrand does not change sign and its absolute value does not

[![Original typesetting on page 443, passage 2](../../scans/p0468/b002.png)](../../scans/p0468/b002.png)

Hence again, if <img class="inline-scan" src="../../scans/p0468/i001.png" alt="Original inline notation, page 443" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.024em"> is fixed, the remainder is arbitrarily small when <i>n</i> is sufficiently large. Of course, the estimate has no meaning for <img class="inline-scan" src="../scans/reflow-bands/p0468/b003-0.png" alt="Printed notation, page 443" width="233" height="66" style="width:2.824em;height:auto;vertical-align:-0.078em">

Summing up,

[![Original typesetting on page 443, passage 4](../../scans/p0468/b004.png)](../../scans/p0468/b004.png)

where the remainder <img class="inline-scan" src="../../scans/p0468/i003.png" alt="Original inline notation, page 443" width="94" height="75" style="width:1.139em;height:auto;vertical-align:-0.218em"> tends to zero as <img class="inline-scan" src="../../scans/p0468/i004.png" alt="Original inline notation, page 443" width="39" height="42" style="width:0.473em;height:auto;vertical-align:-0.012em"> increases, provided that <img class="inline-scan" src="../../scans/p0468/i005.png" alt="Original inline notation, page 443" width="42" height="39" style="width:0.509em;height:auto;vertical-align:0.012em"> lies in the half-open interval <img class="inline-scan" src="../scans/reflow-bands/p0468/b005-0.png" alt="Printed notation, page 443" width="470" height="78" style="width:5.697em;height:auto;vertical-align:-0.211em">

In fact, this reasoning establishes a "uniform" estimate for the remainder, independent of <img class="inline-scan" src="../../scans/p0468/i006.png" alt="Original inline notation, page 443" width="42" height="38" style="width:0.509em;height:auto;vertical-align:0.024em"> and valid for all values of <img class="inline-scan" src="../../scans/p0468/i007.png" alt="Original inline notation, page 443" width="43" height="39" style="width:0.521em;height:auto;vertical-align:0.024em"> in the interval <img class="inline-scan" src="../scans/reflow-bands/p0468/b006-0.png" alt="Printed notation, page 443" width="638" height="78" style="width:7.733em;height:auto;vertical-align:-0.175em"> where <img class="inline-scan" src="../scans/reflow-bands/p0468/b006-1.png" alt="Printed notation, page 443" width="43" height="66" style="width:0.521em;height:auto;vertical-align:-0.041em"> is any number such that <img class="inline-scan" src="../scans/reflow-bands/p0468/b006-2.png" alt="Printed notation, page 443" width="407" height="80" style="width:4.933em;height:auto;vertical-align:-0.199em">

[![Original typesetting, page 443](../scans/reflow-bands/p0468/b006-3.png)](../scans/reflow-bands/p0468/b006-3.png)

The fact that the remainder <img class="inline-scan" src="../../scans/p0468/i008.png" alt="Original inline notation, page 443" width="96" height="75" style="width:1.164em;height:auto;vertical-align:-0.218em"> tends to zero in the half-open interval <img class="inline-scan" src="../scans/reflow-bands/p0468/b007-0.png" alt="Printed notation, page 443" width="441" height="76" style="width:5.345em;height:auto;vertical-align:-0.175em"> is expressed by saying that in this interval the logarithmic

[![Original typesetting, page 443](../scans/reflow-bands/p0468/b007-1.png)](../scans/reflow-bands/p0468/b007-1.png)

If we insert the particular value <img class="inline-scan" src="../scans/reflow-bands/p0468/b007-2.png" alt="Printed notation, page 443" width="284" height="63" style="width:3.442em;height:auto;vertical-align:-0.040em"> in this series, we obtain the remarkable formula

[![Original typesetting on page 443, passage 8](../../scans/p0468/b008.png)](../../scans/p0468/b008.png)

This is one of the relations whose discovery made a deep impression on the early pioneers of the calculus.

For the open interval <img class="inline-scan" src="../scans/reflow-bands/p0468/b009-0.png" alt="Printed notation, page 443" width="467" height="76" style="width:5.661em;height:auto;vertical-align:-0.187em"> we have only to write <img class="inline-scan" src="../scans/reflow-bands/p0468/b009-1.png" alt="Printed notation, page 443" width="114" height="41" style="width:1.382em;height:auto;vertical-align:0.031em"> in place of <img class="inline-scan" src="../scans/p0468/i009.png" alt="Original inline notation, page 443" width="257" height="79" style="width:3.115em;height:auto;vertical-align:-0.218em"> in order to obtain

[![Original typesetting, page 443](../scans/reflow-bands/p0468/b010-0.png)](../scans/reflow-bands/p0468/b010-0.png)

where

[![Original typesetting, page 443](../scans/reflow-bands/p0468/b010-1.png)](../scans/reflow-bands/p0468/b010-1.png)

<img class="inline-scan" src="../../scans/p0468/i010.png" alt="Original inline notation, page 443" width="20" height="30" style="width:0.279em;height:auto;vertical-align:0.349em"> We leave it as an exercise to the reader to ascertain that for all values of <img class="inline-scan" src="../../scans/p0468/i011.png" alt="Original inline notation, page 443" width="37" height="32" style="width:0.516em;height:auto;vertical-align:0.028em"> for which <img class="inline-scan" src="../../scans/p0468/i012.png" alt="Original inline notation, page 443" width="206" height="69" style="width:2.874em;height:auto;vertical-align:-0.153em"> the remainder not only fails to approach zero, but, in fact, that <img class="inline-scan" src="../scans/reflow-inline/p0468/i013-1.png" alt="Original inline notation, page 443" width="107" height="69" style="width:1.493em;height:auto;vertical-align:-0.209em"> increases beyond all bounds as <img class="inline-scan" src="../../scans/p0468/i014.png" alt="Original inline notation, page 443" width="34" height="34" style="width:0.474em;height:auto;vertical-align:0.000em"> increases, so that for such values of <img class="inline-scan" src="../../scans/p0468/i015.png" alt="Original inline notation, page 443" width="37" height="32" style="width:0.516em;height:auto;vertical-align:0.028em"> the polynomial is not a good approximation of the logarithm and becomes worse with increasing <img class="inline-scan" src="../../scans/p0468/i016.png" alt="Original inline notation, page 443" width="51" height="35" style="width:0.712em;height:auto;vertical-align:0.000em">

<a id="page-469"></a>

## Page 444

[Original page](../../scans/p0469.png)

Taking <img class="inline-scan" src="../scans/reflow-bands/p0469/b001-0.png" alt="Printed notation, page 444" width="41" height="43" style="width:0.482em;height:auto;vertical-align:-0.027em"> as even and subtracting <img class="inline-scan" src="../scans/reflow-bands/p0469/b001-1.png" alt="Printed notation, page 444" width="95" height="81" style="width:1.118em;height:auto;vertical-align:-0.227em"> from <img class="inline-scan" src="../scans/reflow-bands/p0469/b001-2.png" alt="Printed notation, page 444" width="157" height="81" style="width:1.847em;height:auto;vertical-align:-0.227em"> we have

[![Original typesetting, page 444](../scans/reflow-bands/p0469/b001-3.png)](../scans/reflow-bands/p0469/b001-3.png)

where the remainder <img class="inline-scan" src="../../scans/p0469/i001.png" alt="Original inline notation, page 444" width="93" height="88" style="width:1.094em;height:auto;vertical-align:-0.188em"> is given by

[![Original typesetting on page 444, passage 2](../../scans/p0469/b002.png)](../../scans/p0469/b002.png)

and where <img class="inline-scan" src="../../scans/p0469/i002.png" alt="Original inline notation, page 444" width="321" height="63" style="width:3.776em;height:auto;vertical-align:-0.024em"> is defined according to <img class="inline-scan" src="../scans/p0469/i003.png" alt="Original inline notation, page 444" width="238" height="83" style="width:2.800em;height:auto;vertical-align:-0.271em">

[![Original typesetting on page 444, passage 3](../../scans/p0469/b003.png)](../../scans/p0469/b003.png)

estimate of the integral that

[![Original typesetting on page 444, passage 4](../../scans/p0469/b004.png)](../../scans/p0469/b004.png)

thus the remainder <img class="inline-scan" src="../../scans/p0469/i004.png" alt="Original inline notation, page 444" width="91" height="87" style="width:1.071em;height:auto;vertical-align:-0.188em"> tends to zero as <img class="inline-scan" src="../../scans/p0469/i005.png" alt="Original inline notation, page 444" width="38" height="41" style="width:0.447em;height:auto;vertical-align:0.000em"> increases, a fact again expressed by writing the expansion as an infinite series:

[![Original typesetting, page 444](../scans/reflow-bands/p0469/b005-0.png)](../scans/reflow-bands/p0469/b005-0.png)

for all values of <img class="inline-scan" src="../scans/reflow-bands/p0469/b005-1.png" alt="Printed notation, page 444" width="44" height="41" style="width:0.518em;height:auto;vertical-align:0.019em"> with <img class="inline-scan" src="../scans/reflow-bands/p0469/b005-2.png" alt="Printed notation, page 444" width="268" height="79" style="width:3.153em;height:auto;vertical-align:-0.193em"> Incidentally, this result also could be

[![Original typesetting, page 444](../scans/reflow-bands/p0469/b005-3.png)](../scans/reflow-bands/p0469/b005-3.png)

is an advantage of this formula that as <img class="inline-scan" src="../../scans/p0469/i006.png" alt="Original inline notation, page 444" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.035em"> traverses the interval from

[![Original typesetting on page 444, passage 6](../../scans/p0469/b006.png)](../../scans/p0469/b006.png)

Thus, if the value of <img class="inline-scan" src="../../scans/p0469/i007.png" alt="Original inline notation, page 444" width="41" height="39" style="width:0.482em;height:auto;vertical-align:0.035em"> is suitably chosen, the series enables us to calculate the value of the logarithm of any positive number, with an error not exceeding the above estimate for <img class="inline-scan" src="../../scans/p0469/i008.png" alt="Original inline notation, page 444" width="111" height="88" style="width:1.306em;height:auto;vertical-align:-0.200em">

<img class="inline-scan" src="../scans/reflow-inline/p0469/i009-1.png" alt="Original printed text, page 444" width="59" height="75" style="width:0.694em;height:auto;vertical-align:-0.188em"> <i>The Inverse Tangent</i>

We can treat the inverse. tangent in a way similar to that of the logarithm, starting with the formula

[![Original typesetting on page 444, passage 7](../../scans/p0469/b007.png)](../../scans/p0469/b007.png)

<a id="page-470"></a>

## Page 445

[Original page](../../scans/p0470.png)

we see at once that in the closed interval <img class="inline-scan" src="../../scans/p0470/i001.png" alt="Original inline notation, page 445" width="440" height="75" style="width:5.280em;height:auto;vertical-align:-0.168em"> the remainder <img class="inline-scan" src="../../scans/p0470/i002.png" alt="Original inline notation, page 445" width="95" height="75" style="width:1.140em;height:auto;vertical-align:-0.228em"> tends to zero as <img class="inline-scan" src="../../scans/p0470/i003.png" alt="Original inline notation, page 445" width="39" height="40" style="width:0.468em;height:auto;vertical-align:-0.012em"> increases, since

[![Original typesetting on page 445, passage 1](../../scans/p0470/b001.png)](../../scans/p0470/b001.png)

From the formula for the remainder we can also easily show that for

[![Original typesetting, page 445](../scans/reflow-bands/p0470/b002-0.png)](../scans/reflow-bands/p0470/b002-0.png)

as <img class="inline-scan" src="../scans/reflow-bands/p0470/b002-1.png" alt="Printed notation, page 445" width="40" height="43" style="width:0.480em;height:auto;vertical-align:-0.029em"> increases.

We have accordingly deduced the infinite series

[![Original typesetting, page 445](../scans/reflow-bands/p0470/b003-0.png)](../scans/reflow-bands/p0470/b003-0.png)

valid for the closed interval <img class="inline-scan" src="../scans/reflow-bands/p0470/b003-1.png" alt="Printed notation, page 445" width="267" height="79" style="width:3.204em;height:auto;vertical-align:-0.197em"> Since <img class="inline-scan" src="../scans/reflow-bands/p0470/b003-2.png" alt="Printed notation, page 445" width="584" height="85" style="width:7.008em;height:auto;vertical-align:-0.221em"> we obtain for <img class="inline-scan" src="../scans/reflow-bands/p0470/b003-3.png" alt="Printed notation, page 445" width="989" height="86" style="width:11.868em;height:auto;vertical-align:-0.305em"> series

[![Original typesetting, page 445](../scans/reflow-bands/p0470/b003-4.png)](../scans/reflow-bands/p0470/b003-4.png)

an expression as remarkable as that found earlier for <img class="inline-scan" src="../../scans/p0470/i004.png" alt="Original inline notation, page 445" width="194" height="84" style="width:2.328em;height:auto;vertical-align:-0.276em">

### 5.3 Taylor’s Theorem {#chapter-05-s3}

[![Original typesetting on page 445, passage 4](../../scans/p0470/b004.png)](../../scans/p0470/b004.png)

Newton's pupil Taylor, observed that the elementary expansion of polynomials lends itself to a wide generalization for nonpolynomial functions, provided that these functions are sufficiently differentiable and that their domain is suitably restricted.

<img class="inline-scan" src="../../scans/p0470/i005.png" alt="Original inline notation, page 445" width="60" height="41" style="width:0.758em;height:auto;vertical-align:-0.038em"> *Taylor's Representation of Polynomials*

[![Original typesetting on page 445, passage 5](../../scans/p0470/b005.png)](../../scans/p0470/b005.png)

This is an entirely elementary algebraic formula concerning a polynomial in <img class="inline-scan" src="../../scans/p0470/i006.png" alt="Original inline notation, page 445" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.036em"> of order <i>n</i>, say

[![Original typesetting on page 445, passage 6](../../scans/p0470/b006.png)](../../scans/p0470/b006.png)

If we replace <i>x</i> by <img class="inline-scan" src="../scans/reflow-inline/p0470/i008-3.png" alt="Original inline notation, page 445" width="374" height="84" style="width:4.488em;height:auto;vertical-align:-0.252em"> and expand each term in powers of <img class="inline-scan" src="../../scans/p0470/i009.png" alt="Original inline notation, page 445" width="60" height="75" style="width:0.720em;height:auto;vertical-align:-0.144em"> there results immediately a representation of the form

[![Original typesetting on page 445, passage 7](../../scans/p0470/b007.png)](../../scans/p0470/b007.png)

Taylor's formula is the relation

[![Original typesetting, page 445](../scans/reflow-bands/p0470/b008-0.png)](../scans/reflow-bands/p0470/b008-0.png)

for the coefficients <img class="inline-scan" src="../scans/reflow-bands/p0470/b008-1.png" alt="Printed notation, page 445" width="62" height="64" style="width:0.744em;height:auto;vertical-align:-0.269em"> in terms of <img class="inline-scan" src="../scans/reflow-bands/p0470/b008-2.png" alt="Printed notation, page 445" width="60" height="87" style="width:0.720em;height:auto;vertical-align:-0.281em"> and its derivatives at <img class="inline-scan" src="../scans/reflow-bands/p0470/b008-3.png" alt="Printed notation, page 445" width="229" height="44" style="width:2.748em;height:auto;vertical-align:-0.029em"> To

[![Original typesetting, page 445](../scans/reflow-bands/p0470/b008-4.png)](../scans/reflow-bands/p0470/b008-4.png)

<a id="page-471"></a>

## Page 446

[Original page](../../scans/p0471.png)

variable, and apply the chain rule which shows that differentiation with respect to <img class="inline-scan" src="../scans/reflow-bands/p0471/b001-0.png" alt="Printed notation, page 446" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.039em"> is the same as differentiation with respect to <img class="inline-scan" src="../scans/reflow-bands/p0471/b001-1.png" alt="Printed notation, page 446" width="396" height="72" style="width:4.614em;height:auto;vertical-align:-0.120em"> Thus successively differentiating the formula <img class="inline-scan" src="../scans/p0471/i001.png" alt="Original inline notation, page 446" width="91" height="78" style="width:1.060em;height:auto;vertical-align:-0.186em"> with respect to hand each time thereafter, substituting <img class="inline-scan" src="../scans/reflow-bands/p0471/b002-0.png" alt="Printed notation, page 446" width="211" height="64" style="width:2.458em;height:auto;vertical-align:-0.015em"> yields <img class="inline-scan" src="../scans/reflow-bands/p0471/b002-1.png" alt="Printed notation, page 446" width="814" height="86" style="width:9.484em;height:auto;vertical-align:-0.272em">

[![Original typesetting, page 446](../scans/reflow-bands/p0471/b002-2.png)](../scans/reflow-bands/p0471/b002-2.png)

and therefore indeed the Taylor formula for polynomials:

[![Original typesetting on page 446, passage 3](../scans/p0471/b003.png)](../scans/p0471/b003.png)

The <img class="inline-scan" src="../scans/reflow-inline/p0471/i002-2.png" alt="Original inline notation, page 446" width="322" height="78" style="width:3.751em;height:auto;vertical-align:-0.198em"> derivative vanishes for a polynomial of degree <i>n</i>, and thus our formula <img class="inline-scan" src="../scans/p0471/i004.png" alt="Original inline notation, page 446" width="92" height="79" style="width:1.072em;height:auto;vertical-align:-0.186em"> naturally terminates.

As stated the formula <img class="inline-scan" src="../scans/p0471/i005.png" alt="Original inline notation, page 446" width="92" height="78" style="width:1.072em;height:auto;vertical-align:-0.198em"> is nothing but an elementary algebraic rearrangement of a polynomial in powers of <img class="inline-scan" src="../scans/reflow-bands/p0471/b004-0.png" alt="Printed notation, page 446" width="229" height="76" style="width:2.668em;height:auto;vertical-align:-0.168em"> into a polynomial in powers of <img class="inline-scan" src="../scans/reflow-bands/p0471/b004-1.png" alt="Printed notation, page 446" width="62" height="64" style="width:0.718em;height:auto;vertical-align:-0.016em">

<img class="inline-scan" src="../scans/p0471/i006.png" alt="Original inline notation, page 446" width="59" height="62" style="width:0.730em;height:auto;vertical-align:-0.049em"> *Taylor's Formula for Nonpolynomial Functions*

Newton and his immediate pupils boldly applied formula (9) to nonpolynomial functions for which the expansion does not automatically stop at the <img class="inline-scan" src="../scans/p0471/i008.png" alt="Original inline notation, page 446" width="114" height="61" style="width:1.328em;height:auto;vertical-align:-0.012em"> term; instead they simply allowed <i>n</i> to increase to infinity, a procedure which for many of the important special functions will be justified later on.

Assuming the function <i>f</i> differentiable at least <i>n</i> times in an interval containing the points <img class="inline-scan" src="../scans/reflow-bands/p0471/b005-0.png" alt="Printed notation, page 446" width="426" height="75" style="width:4.963em;height:auto;vertical-align:-0.121em"> we certainly can no longer write for <img class="inline-scan" src="../scans/reflow-bands/p0471/b005-1.png" alt="Printed notation, page 446" width="320" height="86" style="width:3.728em;height:auto;vertical-align:-0.296em"> an expression as in <img class="inline-scan" src="../scans/reflow-bands/p0471/b005-2.png" alt="Printed notation, page 446" width="94" height="80" style="width:1.095em;height:auto;vertical-align:-0.214em"> of a finite number of powers of <img class="inline-scan" src="../scans/reflow-bands/p0471/b005-3.png" alt="Printed notation, page 446" width="62" height="75" style="width:0.722em;height:auto;vertical-align:-0.156em"> but must account for the discrepancy by an additional "remainder" <img class="inline-scan" src="../scans/p0471/i014.png" alt="Original inline notation, page 446" width="113" height="76" style="width:1.317em;height:auto;vertical-align:-0.198em"> writing tentatively

[![Original typesetting on page 446, passage 6](../scans/p0471/b006.png)](../scans/p0471/b006.png)

in fact, <img class="inline-scan" src="../scans/p0471/i015.png" alt="Original inline notation, page 446" width="134" height="79" style="width:1.561em;height:auto;vertical-align:-0.198em"> is nothing but a definition of the corrective *remainder term* <img class="inline-scan" src="../scans/p0471/i016.png" alt="Original inline notation, page 446" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.198em"> and indicates the expectation that <img class="inline-scan" src="../scans/p0471/i017.png" alt="Original inline notation, page 446" width="94" height="75" style="width:1.095em;height:auto;vertical-align:-0.186em"> might become small and tend to zero for <img class="inline-scan" src="../scans/p0471/i018.png" alt="Original inline notation, page 446" width="265" height="44" style="width:3.087em;height:auto;vertical-align:0.023em"> If the remainder indeed tends to zero, then the formula (10) in the limit <img class="inline-scan" src="../scans/p0471/i020.png" alt="Original inline notation, page 446" width="244" height="44" style="width:2.843em;height:auto;vertical-align:0.023em"> leads to an expansion

[![Original typesetting on page 446, passage 7](../scans/p0471/b007.png)](../scans/p0471/b007.png)

of <i>f</i>(<i>x</i>) as an infinite *power series* in <img class="inline-scan" src="../scans/p0471/i022.png" alt="Original inline notation, page 446" width="60" height="64" style="width:0.699em;height:auto;vertical-align:-0.012em">

The crucial problem, far transcending in difficulty that of the algebraic manipulations in Section <img class="inline-scan" src="../scans/p0471/i023.png" alt="Original inline notation, page 446" width="141" height="61" style="width:1.643em;height:auto;vertical-align:-0.012em"> is then to find estimates for the

<a id="page-472"></a>

## Page 447

[Original page](../../scans/p0472.png)

remainder <img class="inline-scan" src="../scans/reflow-inline/p0472/i001-2.png" alt="Original inline notation, page 447" width="93" height="79" style="width:1.083em;height:auto;vertical-align:-0.198em"> so that the accuracy of Taylor's representation by the

[![Original typesetting, page 447](../scans/reflow-bands/p0472/b001-0.png)](../scans/reflow-bands/p0472/b001-0.png)

Taylor's polynomial <img class="inline-scan" src="../scans/reflow-bands/p0472/b001-1.png" alt="Printed notation, page 447" width="179" height="82" style="width:2.085em;height:auto;vertical-align:-0.214em"> is an approximation to <img class="inline-scan" src="../scans/reflow-bands/p0472/b001-2.png" alt="Printed notation, page 447" width="318" height="87" style="width:3.705em;height:auto;vertical-align:-0.273em"> in the sense that at <img class="inline-scan" src="../../scans/p0472/i002.png" alt="Original inline notation, page 447" width="209" height="62" style="width:2.435em;height:auto;vertical-align:-0.012em"> the functions <img class="inline-scan" src="../scans/reflow-inline/p0472/i003-1.png" alt="Original inline notation, page 447" width="83" height="85" style="width:0.967em;height:auto;vertical-align:-0.268em"> and <i>f</i>, as well as their derivatives

[![Original typesetting on page 447, passage 2](../../scans/p0472/b002.png)](../../scans/p0472/b002.png)

<img class="inline-scan" src="../../scans/p0472/i004.png" alt="Original inline notation, page 447" width="208" height="42" style="width:2.423em;height:auto;vertical-align:-0.023em"> together with its first <i>n</i> derivatives.

### 5.4 Expression and Estimates for the Remainder {#chapter-05-s4}

<img class="inline-scan" src="../../scans/p0472/i006.png" alt="Original inline notation, page 447" width="60" height="41" style="width:0.720em;height:auto;vertical-align:-0.036em"> *Cauchy's and Lagrange's Expressions*

[![Original typesetting on page 447, passage 4](../../scans/p0472/b004.png)](../../scans/p0472/b004.png)

A direct representation of the remainder <img class="inline-scan" src="../../scans/p0472/i007.png" alt="Original inline notation, page 447" width="115" height="75" style="width:1.340em;height:auto;vertical-align:-0.186em"> allowing estimates of its absolute value <img class="inline-scan" src="../../scans/p0472/i008.png" alt="Original inline notation, page 447" width="153" height="79" style="width:1.783em;height:auto;vertical-align:-0.210em"> is the core of Taylor's theorem. The results are easily obtained on the basis of the mean value theorem of calculus. They are moreover related to the *linear approximation of functions by*

[![Original typesetting on page 447, passage 5](../../scans/p0472/b005.png)](../../scans/p0472/b005.png)

Let us first examine again this approximation.

[![Original typesetting on page 447, passage 6](../../scans/p0472/b006.png)](../../scans/p0472/b006.png)

fact of order at least as small as <img class="inline-scan" src="../../scans/p0472/i009.png" alt="Original inline notation, page 447" width="62" height="76" style="width:0.722em;height:auto;vertical-align:-0.151em"> provided that not only <img class="inline-scan" src="../../scans/p0472/i010.png" alt="Original inline notation, page 447" width="79" height="80" style="width:0.920em;height:auto;vertical-align:-0.198em"> but also <img class="inline-scan" src="../../scans/p0472/i011.png" alt="Original inline notation, page 447" width="86" height="81" style="width:1.002em;height:auto;vertical-align:-0.221em"> exists and is continuous in our interval <img class="inline-scan" src="../../scans/p0472/i012.png" alt="Original inline notation, page 447" width="60" height="61" style="width:0.699em;height:auto;vertical-align:-0.035em"> The estimate is obtained if we write again <img class="inline-scan" src="../scans/reflow-bands/p0472/b007-0.png" alt="Printed notation, page 447" width="396" height="77" style="width:4.614em;height:auto;vertical-align:-0.145em"> introduce a remainder <img class="inline-scan" src="../scans/reflow-bands/p0472/b007-1.png" alt="Printed notation, page 447" width="60" height="63" style="width:0.699em;height:auto;vertical-align:-0.051em"> by

[![Original typesetting, page 447](../scans/reflow-bands/p0472/b007-2.png)](../scans/reflow-bands/p0472/b007-2.png)

and now consider <img class="inline-scan" src="../../scans/p0472/i013.png" alt="Original inline notation, page 447" width="39" height="62" style="width:0.454em;height:auto;vertical-align:-0.023em"> as fixed and the initial point <img class="inline-scan" src="../../scans/p0472/i014.png" alt="Original inline notation, page 447" width="42" height="42" style="width:0.489em;height:auto;vertical-align:-0.023em"> as variable; this equation defines <img class="inline-scan" src="../../scans/p0472/i015.png" alt="Original inline notation, page 447" width="58" height="59" style="width:0.676em;height:auto;vertical-align:-0.023em"> as a function of <img class="inline-scan" src="../../scans/p0472/i016.png" alt="Original inline notation, page 447" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.023em"> in the interval <img class="inline-scan" src="../../scans/p0472/i017.png" alt="Original inline notation, page 447" width="69" height="70" style="width:0.804em;height:auto;vertical-align:-0.151em"> then differentiation with respect to the variable <img class="inline-scan" src="../../scans/p0472/i018.png" alt="Original inline notation, page 447" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.012em"> yields zero on the left-hand side since <img class="inline-scan" src="../scans/reflow-bands/p0472/b008-0.png" alt="Printed notation, page 447" width="151" height="80" style="width:1.759em;height:auto;vertical-align:-0.214em"> is constant and the rule for differentiating a product shows

[![Original typesetting, page 447](../scans/reflow-bands/p0472/b008-1.png)](../scans/reflow-bands/p0472/b008-1.png)

and hence

[![Original typesetting, page 447](../scans/reflow-bands/p0472/b009-0.png)](../scans/reflow-bands/p0472/b009-0.png)

Now, for <img class="inline-scan" src="../scans/reflow-bands/p0472/b009-1.png" alt="Printed notation, page 447" width="208" height="63" style="width:2.423em;height:auto;vertical-align:-0.016em"> we obviously have <img class="inline-scan" src="../scans/reflow-bands/p0472/b009-2.png" alt="Printed notation, page 447" width="341" height="81" style="width:3.973em;height:auto;vertical-align:-0.203em"> By the mean value

[![Original typesetting, page 447](../scans/reflow-bands/p0472/b009-3.png)](../scans/reflow-bands/p0472/b009-3.png)

not otherwise specified value between <img class="inline-scan" src="../scans/reflow-bands/p0472/b009-4.png" alt="Printed notation, page 447" width="294" height="76" style="width:3.425em;height:auto;vertical-align:-0.155em"> because of <img class="inline-scan" src="../scans/reflow-bands/p0472/b009-5.png" alt="Printed notation, page 447" width="318" height="82" style="width:3.705em;height:auto;vertical-align:-0.202em"> we

[![Original typesetting, page 447](../scans/reflow-bands/p0472/b009-6.png)](../scans/reflow-bands/p0472/b009-6.png)

<a id="page-473"></a>

## Page 448

[Original page](../../scans/p0473.png)

Since <img class="inline-scan" src="../scans/reflow-inline/p0473/i001-2.png" alt="Original inline notation, page 448" width="220" height="88" style="width:2.563em;height:auto;vertical-align:-0.245em"> is bounded in an interval around <img class="inline-scan" src="../../scans/p0473/i002.png" alt="Original inline notation, page 448" width="61" height="54" style="width:0.711em;height:auto;vertical-align:-0.163em"> we obtain finally an estimate that shows that the remainder or "error" <img class="inline-scan" src="../../scans/p0473/i003.png" alt="Original inline notation, page 448" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.245em"> is small of at least second order in <img class="inline-scan" src="../../scans/p0473/i004.png" alt="Original inline notation, page 448" width="69" height="61" style="width:0.804em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 448, passage 1](../../scans/p0473/b001.png)](../../scans/p0473/b001.png)

We <img class="inline-scan" src="../scans/reflow-inline/p0473/i005-2.png" alt="Original inline notation, page 448" width="147" height="63" style="width:1.713em;height:auto;vertical-align:0.000em"> from the special case <img class="inline-scan" src="../../scans/p0473/i006.png" alt="Original inline notation, page 448" width="199" height="60" style="width:2.318em;height:auto;vertical-align:0.000em"> to that of any order <i>n</i>. The direct characterization of the remainder <img class="inline-scan" src="../../scans/p0473/i008.png" alt="Original inline notation, page 448" width="94" height="76" style="width:1.095em;height:auto;vertical-align:-0.221em"> is achieved by the same device as for <img class="inline-scan" src="../scans/reflow-bands/p0473/b002-0.png" alt="Printed notation, page 448" width="229" height="64" style="width:2.668em;height:auto;vertical-align:-0.028em"> We assume that <img class="inline-scan" src="../scans/reflow-bands/p0473/b002-1.png" alt="Printed notation, page 448" width="598" height="73" style="width:6.967em;height:auto;vertical-align:-0.121em"> are points in an interval <i>J</i> in which <img class="inline-scan" src="../../scans/p0473/i010.png" alt="Original inline notation, page 448" width="149" height="77" style="width:1.736em;height:auto;vertical-align:-0.186em"> is defined and has continuous derivatives up to the order <img class="inline-scan" src="../scans/reflow-bands/p0473/b003-0.png" alt="Printed notation, page 448" width="228" height="71" style="width:2.656em;height:auto;vertical-align:-0.110em"> We consider <img class="inline-scan" src="../scans/reflow-bands/p0473/b003-1.png" alt="Printed notation, page 448" width="43" height="44" style="width:0.501em;height:auto;vertical-align:-0.028em"> as the independent variable and keep the end point <img class="inline-scan" src="../../scans/p0473/i011.png" alt="Original inline notation, page 448" width="40" height="62" style="width:0.466em;height:auto;vertical-align:0.000em"> fixed. In formula <img class="inline-scan" src="../../scans/p0473/i012.png" alt="Original inline notation, page 448" width="416" height="86" style="width:4.847em;height:auto;vertical-align:-0.268em"> which defines <img class="inline-scan" src="../scans/reflow-inline/p0473/i013-1.png" alt="Original inline notation, page 448" width="211" height="80" style="width:2.458em;height:auto;vertical-align:-0.210em"> we write <img class="inline-scan" src="../scans/reflow-inline/p0473/i014-2.png" alt="Original printed text, page 448" width="210" height="63" style="width:2.447em;height:auto;vertical-align:0.000em"> instead of <i>h</i>. Differentiating and taking into account that <img class="inline-scan" src="../../scans/p0473/i018.png" alt="Original inline notation, page 448" width="152" height="78" style="width:1.771em;height:auto;vertical-align:-0.186em"> is constant, we find from the product rule that almost all terms cancel out, and we are left with the formula.

[![Original typesetting on page 448, passage 4](../../scans/p0473/b004.png)](../../scans/p0473/b004.png)

for every value <img class="inline-scan" src="../../scans/p0473/i019.png" alt="Original inline notation, page 448" width="39" height="42" style="width:0.454em;height:auto;vertical-align:-0.012em"> in the interval. Since for <img class="inline-scan" src="../../scans/p0473/i020.png" alt="Original inline notation, page 448" width="209" height="63" style="width:2.435em;height:auto;vertical-align:-0.023em"> the remainder <img class="inline-scan" src="../scans/reflow-inline/p0473/i021-1.png" alt="Original inline notation, page 448" width="94" height="79" style="width:1.095em;height:auto;vertical-align:-0.210em"> is zero, this direct expression for its derivative as a function of <i>a</i> completely

[![Original typesetting on page 448, passage 5](../../scans/p0473/b005.png)](../../scans/p0473/b005.png)

This is an *exact integral representation of the remainder.*

An estimate for <img class="inline-scan" src="../scans/reflow-inline/p0473/i024-2.png" alt="Original printed text, page 448" width="92" height="80" style="width:1.072em;height:auto;vertical-align:-0.210em"> similar to the one obtained above for <img class="inline-scan" src="../scans/reflow-inline/p0473/i026-2.png" alt="Original printed text, page 448" width="200" height="63" style="width:2.330em;height:auto;vertical-align:-0.023em"> follows directly by the mean value theorem of calculus applied to <img class="inline-scan" src="../scans/p0473/i027.png" alt="Original inline notation, page 448" width="165" height="78" style="width:1.922em;height:auto;vertical-align:-0.175em">

[![Original typesetting on page 448, passage 6](../../scans/p0473/b006.png)](../../scans/p0473/b006.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0473/i028-2.png" alt="Original inline notation, page 448" width="37" height="72" style="width:0.431em;height:auto;vertical-align:-0.128em"> is a suitable, not specified, intermediate value between <i>a</i> and <i>b</i>. The same estimate can also be obtained by applying to the expression <img class="inline-scan" src="../scans/p0473/i030.png" alt="Original inline notation, page 448" width="134" height="78" style="width:1.561em;height:auto;vertical-align:-0.198em"> the mean value theorem of integral calculus (Chapter <img class="inline-scan" src="../scans/p0473/i031.png" alt="Original inline notation, page 448" width="355" height="85" style="width:4.136em;height:auto;vertical-align:-0.245em">

[![Original typesetting on page 448, passage 7](../../scans/p0473/b007.png)](../../scans/p0473/b007.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0473/i032-2.png" alt="Original inline notation, page 448" width="37" height="66" style="width:0.431em;height:auto;vertical-align:-0.035em"> is an unspecified quantity between 0 and 1.

<a id="page-474"></a>

## Page 449

[Original page](../../scans/p0474.png)

We can also apply to the integral (17) for <img class="inline-scan" src="../scans/reflow-inline/p0474/i001-3.png" alt="Original inline notation, page 449" width="95" height="79" style="width:1.129em;height:auto;vertical-align:-0.214em"> the *generalized mean* *value theorem* of integral calculus (see <img class="inline-scan" src="../scans/p0474/i002.png" alt="Original inline notation, page 449" width="248" height="86" style="width:2.947em;height:auto;vertical-align:-0.297em"> taking for the "weight

[![Original typesetting on page 449, passage 1](../../scans/p0474/b001.png)](../../scans/p0474/b001.png)

sign throughout the interval of <img class="inline-scan" src="../scans/reflow-inline/p0474/i003-1.png" alt="Original inline notation, page 449" width="433" height="85" style="width:5.145em;height:auto;vertical-align:-0.273em"> Then

[![Original typesetting on page 449, passage 2](../../scans/p0474/b002.png)](../../scans/p0474/b002.png)

yields *Lagrange's* form for the remainder

[![Original typesetting on page 449, passage 3](../../scans/p0474/b003.png)](../../scans/p0474/b003.png)

with a suitable quantity <img class="inline-scan" src="../scans/reflow-inline/p0474/i004-1.png" alt="Original inline notation, page 449" width="35" height="85" style="width:0.416em;height:auto;vertical-align:-0.261em"> satisfying <img class="inline-scan" src="../scans/reflow-inline/p0474/i004-3.png" alt="Original inline notation, page 449" width="393" height="85" style="width:4.669em;height:auto;vertical-align:-0.261em"> Lagrange's form is particularly suggestive, and hence more commonly applied, since it makes the remainder <img class="inline-scan" src="../scans/p0474/i005.png" alt="Original inline notation, page 449" width="95" height="75" style="width:1.129em;height:auto;vertical-align:-0.214em"> in the formula

[![Original typesetting on page 449, passage 4](../../scans/p0474/b004.png)](../../scans/p0474/b004.png)

look like the term <img class="inline-scan" src="../../scans/p0474/i006.png" alt="Original inline notation, page 449" width="765" height="90" style="width:9.089em;height:auto;vertical-align:-0.297em"> that would arise in the expansion (22) to one order higher, only with the argument <i>a</i> replaced by the intermediate value <img class="inline-scan" src="../scans/reflow-bands/p0474/b005-0.png" alt="Printed notation, page 449" width="269" height="75" style="width:3.196em;height:auto;vertical-align:-0.135em">

For a function <i>f</i> for which <img class="inline-scan" src="../scans/reflow-inline/p0474/i010-2.png" alt="Original printed text, page 449" width="201" height="82" style="width:2.388em;height:auto;vertical-align:-0.226em"> is continuous in a closed interval containing the point <img class="inline-scan" src="../../scans/p0474/i012.png" alt="Original inline notation, page 449" width="60" height="54" style="width:0.713em;height:auto;vertical-align:-0.178em"> the quantity <img class="inline-scan" src="../../scans/p0474/i013.png" alt="Original inline notation, page 449" width="335" height="86" style="width:3.980em;height:auto;vertical-align:-0.273em"> has a fixed bound <img class="inline-scan" src="../../scans/p0474/i014.png" alt="Original inline notation, page 449" width="97" height="60" style="width:1.152em;height:auto;vertical-align:-0.012em"> Since then

[![Original typesetting on page 449, passage 6](../../scans/p0474/b006.png)](../../scans/p0474/b006.png)

the Taylor polynomial <img class="inline-scan" src="../../scans/p0474/i015.png" alt="Original inline notation, page 449" width="181" height="80" style="width:2.150em;height:auto;vertical-align:-0.226em"> gives for fixed <img class="inline-scan" src="../../scans/p0474/i016.png" alt="Original inline notation, page 449" width="38" height="41" style="width:0.451em;height:auto;vertical-align:-0.024em"> an approximation to the <img class="inline-scan" src="../scans/reflow-bands/p0474/b007-0.png" alt="Printed notation, page 449" width="627" height="80" style="width:7.450em;height:auto;vertical-align:-0.218em"> with an error of order at least <img class="inline-scan" src="../scans/reflow-bands/p0474/b007-1.png" alt="Printed notation, page 449" width="388" height="75" style="width:4.610em;height:auto;vertical-align:-0.146em">

Our interest will be directed chiefly toward the question whether the remainder <img class="inline-scan" src="../scans/reflow-inline/p0474/i017-2.png" alt="Original inline notation, page 449" width="93" height="79" style="width:1.105em;height:auto;vertical-align:-0.214em"> tends to zero as <img class="inline-scan" src="../../scans/p0474/i018.png" alt="Original inline notation, page 449" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.012em"> increases; if this is the case, we say that we have expanded the function in an infinite Taylor series

[![Original typesetting on page 449, passage 8](../../scans/p0474/b008.png)](../../scans/p0474/b008.png)

<img class="inline-scan" src="../../scans/p0474/i019.png" alt="Original inline notation, page 449" width="20" height="29" style="width:0.279em;height:auto;vertical-align:0.279em"> The generalized mean value theorem was proved for the case of a positive <img class="inline-scan" src="../../scans/p0474/i020.png" alt="Original inline notation, page 449" width="136" height="72" style="width:1.898em;height:auto;vertical-align:-0.279em"> but it applies equally well when <img class="inline-scan" src="../../scans/p0474/i021.png" alt="Original inline notation, page 449" width="116" height="71" style="width:1.619em;height:auto;vertical-align:-0.279em"> is negative throughout the interval of integration.

<a id="page-475"></a>

## Page 450

[Original page](../../scans/p0475.png)

[![Original typesetting on page 450, passage 1](../../scans/p0475/b001.png)](../../scans/p0475/b001.png)

in particular, if we first put <img class="inline-scan" src="../../scans/p0475/i001.png" alt="Original inline notation, page 450" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.024em"> and then write <img class="inline-scan" src="../../scans/p0475/i002.png" alt="Original inline notation, page 450" width="42" height="39" style="width:0.504em;height:auto;vertical-align:0.012em"> in place of <i>h</i>, we obtain the "power series"

[![Original typesetting on page 450, passage 2](../../scans/p0475/b002.png)](../../scans/p0475/b002.png)

We shall discuss examples in Section <img class="inline-scan" src="../../scans/p0475/i004.png" alt="Original inline notation, page 450" width="119" height="62" style="width:1.428em;height:auto;vertical-align:-0.036em">

For applications the finite Taylor expansion <img class="inline-scan" src="../../scans/p0475/i005.png" alt="Original inline notation, page 450" width="133" height="79" style="width:1.596em;height:auto;vertical-align:-0.216em"> for a fixed <img class="inline-scan" src="../../scans/p0475/i006.png" alt="Original inline notation, page 450" width="39" height="41" style="width:0.468em;height:auto;vertical-align:-0.012em"> with the remainder term is just as important. If we let <img class="inline-scan" src="../../scans/p0475/i007.png" alt="Original inline notation, page 450" width="39" height="62" style="width:0.468em;height:auto;vertical-align:-0.012em"> tend to zero in this formula in the terminology of Chapter <img class="inline-scan" src="../../scans/p0475/i008.png" alt="Original inline notation, page 450" width="329" height="83" style="width:3.948em;height:auto;vertical-align:-0.288em"> the various terms of the series tend to zero with different orders of magnitude in <i>h</i>. The <img class="inline-scan" src="../../scans/p0475/i010.png" alt="Original inline notation, page 450" width="526" height="84" style="width:6.312em;height:auto;vertical-align:-0.264em"> represents the term of zero order in Taylor's series, the expression <img class="inline-scan" src="../scans/reflow-inline/p0475/i011-2.png" alt="Original inline notation, page 450" width="199" height="87" style="width:2.388em;height:auto;vertical-align:-0.288em"> the term of first order, the expression <img class="inline-scan" src="../scans/reflow-inline/p0475/i012-1.png" alt="Original inline notation, page 450" width="331" height="89" style="width:3.972em;height:auto;vertical-align:-0.288em"> the term of second order, etc. We see from the form of the remainder that in <img class="inline-scan" src="../scans/p0475/i013.png" alt="Original inline notation, page 450" width="364" height="84" style="width:4.368em;height:auto;vertical-align:-0.288em"> a function as far as the term of <img class="inline-scan" src="../../scans/p0475/i014.png" alt="Original inline notation, page 450" width="113" height="62" style="width:1.356em;height:auto;vertical-align:-0.024em"> order we make an error which tends to zero of order <img class="inline-scan" src="../scans/reflow-bands/p0475/b003-0.png" alt="Printed notation, page 450" width="451" height="80" style="width:5.412em;height:auto;vertical-align:-0.220em"> tends to zero. The nearer the point <img class="inline-scan" src="../scans/reflow-bands/p0475/b003-1.png" alt="Printed notation, page 450" width="208" height="72" style="width:2.496em;height:auto;vertical-align:-0.124em"> lies to the point <img class="inline-scan" src="../scans/reflow-bands/p0475/b003-2.png" alt="Printed notation, page 450" width="63" height="56" style="width:0.756em;height:auto;vertical-align:-0.172em"> the better is the representation of the function <img class="inline-scan" src="../scans/reflow-bands/p0475/b003-3.png" alt="Printed notation, page 450" width="318" height="81" style="width:3.816em;height:auto;vertical-align:-0.220em"> by the approximating polynomial <img class="inline-scan" src="../scans/reflow-bands/p0475/b003-4.png" alt="Printed notation, page 450" width="215" height="85" style="width:2.580em;height:auto;vertical-align:-0.208em"> in the cases of greatest interest the approximation in the immediate neighborhood of the point <img class="inline-scan" src="../../scans/p0475/i015.png" alt="Original inline notation, page 450" width="41" height="39" style="width:0.492em;height:auto;vertical-align:0.000em"> can be improved by increasing the value

[![Original typesetting on page 450, passage 4](../../scans/p0475/b004.png)](../../scans/p0475/b004.png)

<img class="inline-scan" src="../../scans/p0475/i016.png" alt="Original inline notation, page 450" width="60" height="61" style="width:0.766em;height:auto;vertical-align:0.000em"> *An Alternative Derivation of Taylor's Formula*

The integral representation <img class="inline-scan" src="../../scans/p0475/i017.png" alt="Original inline notation, page 450" width="133" height="80" style="width:1.596em;height:auto;vertical-align:-0.228em"> for the remainder term <img class="inline-scan" src="../../scans/p0475/i018.png" alt="Original inline notation, page 450" width="94" height="75" style="width:1.128em;height:auto;vertical-align:-0.204em"> in Taylor's theorem was based on formula (16) for <img class="inline-scan" src="../scans/reflow-inline/p0475/i019-3.png" alt="Original inline notation, page 450" width="230" height="82" style="width:2.760em;height:auto;vertical-align:-0.216em"> Because of the importance of the theorem we give here a different version of the derivation, which leads directly to the expression for <img class="inline-scan" src="../../scans/p0475/i020.png" alt="Original inline notation, page 450" width="92" height="77" style="width:1.104em;height:auto;vertical-align:-0.228em"> by repeated *integration by parts* starting with the formula:

[![Original typesetting on page 450, passage 5](../../scans/p0475/b005.png)](../../scans/p0475/b005.png)

To transform <img class="inline-scan" src="../../scans/p0475/i021.png" alt="Original inline notation, page 450" width="135" height="81" style="width:1.620em;height:auto;vertical-align:-0.228em"> by successive integration by parts, we introduce

[![Original typesetting on page 450, passage 6](../../scans/p0475/b006.png)](../../scans/p0475/b006.png)

the functions

[![Original typesetting on page 450, passage 7](../../scans/p0475/b007.png)](../../scans/p0475/b007.png)

by the relations:

[![Original typesetting on page 450, passage 8](../../scans/p0475/b008.png)](../../scans/p0475/b008.png)

and the conditions

[![Original typesetting on page 450, passage 9](../../scans/p0475/b009.png)](../../scans/p0475/b009.png)

where we consider <img class="inline-scan" src="../../scans/p0475/i022.png" alt="Original inline notation, page 450" width="39" height="62" style="width:0.468em;height:auto;vertical-align:-0.012em"> as a fixed parameter. Clearly, the conditions <img class="inline-scan" src="../../scans/p0475/i023.png" alt="Original inline notation, page 450" width="136" height="78" style="width:1.632em;height:auto;vertical-align:-0.156em"> and (26) determine successively all <img class="inline-scan" src="../../scans/p0475/i025.png" alt="Original inline notation, page 450" width="176" height="85" style="width:2.112em;height:auto;vertical-align:-0.240em"> As is verified immediately

<a id="page-476"></a>

## Page 451

[Original page](../../scans/p0476.png)

the <img class="inline-scan" src="../scans/reflow-inline/p0476/i001-2.png" alt="Original inline notation, page 451" width="159" height="86" style="width:1.853em;height:auto;vertical-align:-0.233em"> are just the polynomials

[![Original typesetting on page 451, passage 1](../../scans/p0476/b001.png)](../../scans/p0476/b001.png)

We note in passing that the functions <img class="inline-scan" src="../../scans/p0476/i002.png" alt="Original inline notation, page 451" width="66" height="73" style="width:0.843em;height:auto;vertical-align:-0.255em"> originate from each other by successive integration, leaving constants of integration open; therefore the defining conditions <img class="inline-scan" src="../../scans/p0476/i003.png" alt="Original inline notation, page 451" width="124" height="70" style="width:1.583em;height:auto;vertical-align:-0.191em"> could also be satisfied by functions satisfying other side conditions instead of <img class="inline-scan" src="../scans/reflow-bands/p0476/b002-0.png" alt="Printed notation, page 451" width="540" height="83" style="width:6.894em;height:auto;vertical-align:-0.312em">

[![Original typesetting, page 451](../scans/reflow-bands/p0476/b002-1.png)](../scans/reflow-bands/p0476/b002-1.png)

integrating the last term again by parts, we find

[![Original typesetting on page 451, passage 3](../../scans/p0476/b003.png)](../../scans/p0476/b003.png)

and repeating the process <i>n</i> times,

[![Original typesetting on page 451, passage 4](../../scans/p0476/b004.png)](../../scans/p0476/b004.png)

where, by the definition of <img class="inline-scan" src="../../scans/p0476/i005.png" alt="Original inline notation, page 451" width="103" height="84" style="width:1.200em;height:auto;vertical-align:-0.210em">

[![Original typesetting on page 451, passage 5](../../scans/p0476/b005.png)](../../scans/p0476/b005.png)

Thus we have again proved

<img class="inline-scan" src="../scans/reflow-bands/p0476/b006-0.png" alt="Printed notation, page 451" width="958" height="80" style="width:11.271em;height:auto;vertical-align:-0.204em"> <em>Junction</em> <img class="inline-scan" src="../scans/reflow-bands/p0476/b006-1.png" alt="Printed notation, page 451" width="302" height="81" style="width:3.553em;height:auto;vertical-align:-0.216em"> <em>continuous derivatives</em>

[![Original typesetting, page 451](../scans/reflow-bands/p0476/b006-2.png)](../scans/reflow-bands/p0476/b006-2.png)

<a id="page-477"></a>

## Page 452

[Original page](../../scans/p0477.png)

*with the remainder* <img class="inline-scan" src="../scans/p0477/i001.png" alt="Original inline notation, page 452" width="114" height="74" style="width:1.396em;height:auto;vertical-align:-0.220em"> *depending on* <img class="inline-scan" src="../scans/reflow-inline/p0477/i002-1.png" alt="Original inline notation, page 452" width="150" height="75" style="width:1.837em;height:auto;vertical-align:-0.171em"> <i>and</i> <i>b</i>, *given by the expression*

[![Original typesetting on page 452, passage 1](../../scans/p0477/b001.png)](../../scans/p0477/b001.png)

By changes of notation we obtain slightly different expressions of the

[![Original typesetting on page 452, passage 2](../../scans/p0477/b002.png)](../../scans/p0477/b002.png)

If we set <img class="inline-scan" src="../scans/reflow-inline/p0477/i003-2.png" alt="Original printed text, page 452" width="208" height="63" style="width:2.496em;height:auto;vertical-align:-0.024em"> and write <i>x</i> in place of <i>h</i>, we <img class="inline-scan" src="../scans/reflow-inline/p0477/i005-4.png" alt="Original printed text, page 452" width="249" height="76" style="width:2.988em;height:auto;vertical-align:-0.156em">

[![Original typesetting on page 452, passage 3](../../scans/p0477/b003.png)](../../scans/p0477/b003.png)

with the remainder

[![Original typesetting on page 452, passage 4](../../scans/p0477/b004.png)](../../scans/p0477/b004.png)

Applying the mean value theorem of integral calculus or its generalized form to the integral leads to the Cauchy formula

[![Original typesetting on page 452, passage 5](../../scans/p0477/b005.png)](../../scans/p0477/b005.png)

and respectively, the Lagrange formula

[![Original typesetting on page 452, passage 6](../../scans/p0477/b006.png)](../../scans/p0477/b006.png)

for the remainder, as was shown before <img class="inline-scan" src="../scans/reflow-inline/p0477/i006-1.png" alt="Original inline notation, page 452" width="291" height="84" style="width:3.492em;height:auto;vertical-align:-0.276em"> Here <img class="inline-scan" src="../scans/reflow-inline/p0477/i006-3.png" alt="Original inline notation, page 452" width="35" height="84" style="width:0.420em;height:auto;vertical-align:-0.276em"> is a suitable nonspecified number with <img class="inline-scan" src="../scans/p0477/i007.png" alt="Original inline notation, page 452" width="366" height="75" style="width:4.392em;height:auto;vertical-align:-0.180em"> (not the same in both formulas).

[![Original typesetting on page 452, passage 7](../../scans/p0477/b007.png)](../../scans/p0477/b007.png)

<img class="inline-scan" src="../../scans/p0477/i008.png" alt="Original inline notation, page 452" width="18" height="30" style="width:0.257em;height:auto;vertical-align:0.271em"> This special case of the theorem is sometimes without historical justification, called Maclaurin's theorem. Taylor's general theorem was published in <img class="inline-scan" src="../../scans/p0477/i009.png" alt="Original inline notation, page 452" width="157" height="61" style="width:2.243em;height:auto;vertical-align:-0.171em"> Maclaurin's special result, in <img class="inline-scan" src="../../scans/p0477/i010.png" alt="Original inline notation, page 452" width="148" height="50" style="width:2.114em;height:auto;vertical-align:0.000em">

<a id="page-478"></a>

## Page 453

[Original page](../../scans/p0478.png)

[![Original typesetting on page 453, passage 1](../../scans/p0478/b001.png)](../../scans/p0478/b001.png)

As an exercise, the reader should construct functions <img class="inline-scan" src="../scans/reflow-inline/p0478/i001-1.png" alt="Original inline notation, page 453" width="71" height="87" style="width:0.827em;height:auto;vertical-align:-0.256em"> satisfying <img class="inline-scan" src="../../scans/p0478/i002.png" alt="Original inline notation, page 453" width="133" height="77" style="width:1.550em;height:auto;vertical-align:-0.210em"> for which the side conditions <img class="inline-scan" src="../../scans/p0478/i003.png" alt="Original inline notation, page 453" width="134" height="78" style="width:1.561em;height:auto;vertical-align:-0.198em"> are replaced by the relations

[![Original typesetting on page 453, passage 2](../../scans/p0478/b002.png)](../../scans/p0478/b002.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0478/i004-2.png" alt="Original inline notation, page 453" width="192" height="77" style="width:2.237em;height:auto;vertical-align:-0.175em"> (see Chapter <img class="inline-scan" src="../../scans/p0478/i005.png" alt="Original inline notation, page 453" width="56" height="73" style="width:0.652em;height:auto;vertical-align:-0.140em"> Appendix A).

### 5.5 Expansions of the Elementary Functions {#chapter-05-s5}

The preceding general results permit us to expand the simple elementary functions in Taylor series. Expansions of other functions will be discussed in Chapter 7.

<i>a</i>. <i>The Exponential Function</i>

First we expand the exponential function, <img class="inline-scan" src="../../scans/p0478/i008.png" alt="Original inline notation, page 453" width="361" height="77" style="width:4.206em;height:auto;vertical-align:-0.210em"> In this case all the derivatives are identical with <img class="inline-scan" src="../../scans/p0478/i009.png" alt="Original inline notation, page 453" width="151" height="84" style="width:1.759em;height:auto;vertical-align:-0.256em"> and have the value <img class="inline-scan" src="../scans/reflow-inline/p0478/i010-1.png" alt="Original inline notation, page 453" width="22" height="61" style="width:0.256em;height:auto;vertical-align:-0.023em"> for <img class="inline-scan" src="../scans/reflow-bands/p0478/b003-0.png" alt="Printed notation, page 453" width="230" height="63" style="width:2.680em;height:auto;vertical-align:-0.028em"> Lagrange's form for the remainder <img class="inline-scan" src="../scans/reflow-bands/p0478/b003-1.png" alt="Printed notation, page 453" width="281" height="85" style="width:3.274em;height:auto;vertical-align:-0.273em"> Equation <img class="inline-scan" src="../scans/reflow-bands/p0478/b003-2.png" alt="Printed notation, page 453" width="183" height="80" style="width:2.132em;height:auto;vertical-align:-0.203em"> yields at once the formula:

[![Original typesetting on page 453, passage 4](../../scans/p0478/b004.png)](../../scans/p0478/b004.png)

If we now let <img class="inline-scan" src="../../scans/p0478/i011.png" alt="Original inline notation, page 453" width="41" height="42" style="width:0.478em;height:auto;vertical-align:-0.012em"> increase beyond all bounds, the remainder <img class="inline-scan" src="../scans/reflow-inline/p0478/i012-1.png" alt="Original inline notation, page 453" width="92" height="80" style="width:1.072em;height:auto;vertical-align:-0.221em"> tends to zero for any fixed value of <img class="inline-scan" src="../scans/reflow-bands/p0478/b005-0.png" alt="Printed notation, page 453" width="62" height="44" style="width:0.722em;height:auto;vertical-align:-0.051em"> To prove this we note first that <img class="inline-scan" src="../scans/reflow-bands/p0478/b005-1.png" alt="Printed notation, page 453" width="325" height="91" style="width:3.786em;height:auto;vertical-align:-0.203em"> since <img class="inline-scan" src="../scans/reflow-bands/p0478/b005-2.png" alt="Printed notation, page 453" width="68" height="60" style="width:0.792em;height:auto;vertical-align:-0.063em"> is a monotone increasing function. Let <img class="inline-scan" src="../scans/reflow-bands/p0478/b005-3.png" alt="Printed notation, page 453" width="65" height="43" style="width:0.757em;height:auto;vertical-align:-0.051em"> be any integer greater than <img class="inline-scan" src="../scans/reflow-inline/p0478/i014-2.png" alt="Original printed text, page 453" width="167" height="77" style="width:1.946em;height:auto;vertical-align:-0.175em"> Then for all <img class="inline-scan" src="../scans/reflow-inline/p0478/i015-2.png" alt="Original printed text, page 453" width="628" height="82" style="width:7.316em;height:auto;vertical-align:-0.198em"> and

[![Original typesetting on page 453, passage 6](../../scans/p0478/b006.png)](../../scans/p0478/b006.png)

so that

[![Original typesetting on page 453, passage 7](../../scans/p0478/b007.png)](../../scans/p0478/b007.png)

Since the first two factors on the right are independent of <i>n</i>, whereas 1/2<sup><i>n</i></sup> → 0 for <i>n</i> → ∞ our statement is proved.

<a id="page-479"></a>

## Page 454

[Original page](../../scans/p0479.png)

The function <img class="inline-scan" src="../../scans/p0479/i001.png" alt="Original inline notation, page 454" width="65" height="56" style="width:0.757em;height:auto;vertical-align:0.023em"> therefore is represented by the infinite series

[![Original typesetting on page 454, passage 1](../../scans/p0479/b001.png)](../../scans/p0479/b001.png)

This expansion is *valid for all values of* <img class="inline-scan" src="../../scans/p0479/i002.png" alt="Original inline notation, page 454" width="58" height="43" style="width:0.680em;height:auto;vertical-align:-0.047em"> In particular, for <img class="inline-scan" src="../scans/reflow-inline/p0479/i003-1.png" alt="Original inline notation, page 454" width="199" height="61" style="width:2.334em;height:auto;vertical-align:-0.035em"> we obtain again the infinite series that served to define the number <img class="inline-scan" src="../scans/p0479/i004.png" alt="Original inline notation, page 454" width="141" height="64" style="width:1.643em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 454, passage 2](../../scans/p0479/b002.png)](../../scans/p0479/b002.png)

Of course, for numerical calculations we must make use of the form of Taylor's theorem with the remainder; for <img class="inline-scan" src="../scans/reflow-inline/p0479/i005-1.png" alt="Original inline notation, page 454" width="228" height="74" style="width:2.656em;height:auto;vertical-align:-0.151em"> for example, (compare with similar computation on <img class="inline-scan" src="../scans/p0479/i006.png" alt="Original inline notation, page 454" width="219" height="86" style="width:2.551em;height:auto;vertical-align:-0.303em"> we have

[![Original typesetting on page 454, passage 3](../../scans/p0479/b003.png)](../../scans/p0479/b003.png)

If we wish to calculate <img class="inline-scan" src="../../scans/p0479/i007.png" alt="Original inline notation, page 454" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.023em"> with an error of at most <img class="inline-scan" src="../../scans/p0479/i008.png" alt="Original inline notation, page 454" width="307" height="82" style="width:3.577em;height:auto;vertical-align:-0.221em"> we need only choose <i>n</i> so large that the remainder is less than <img class="inline-scan" src="../../scans/p0479/i010.png" alt="Original inline notation, page 454" width="307" height="82" style="width:3.577em;height:auto;vertical-align:-0.221em"> and since this remainder is certainly <img class="inline-scan" src="../scans/reflow-bands/p0479/b004-0.png" alt="Printed notation, page 454" width="149" height="68" style="width:1.736em;height:auto;vertical-align:-0.063em"> than <img class="inline-scan" src="../scans/reflow-bands/p0479/b004-1.png" alt="Printed notation, page 454" width="383" height="85" style="width:4.462em;height:auto;vertical-align:-0.249em"> it suffices to choose <img class="inline-scan" src="../scans/reflow-bands/p0479/b004-2.png" alt="Printed notation, page 454" width="228" height="73" style="width:2.656em;height:auto;vertical-align:-0.156em"> since <img class="inline-scan" src="../scans/reflow-bands/p0479/b004-3.png" alt="Printed notation, page 454" width="444" height="78" style="width:5.173em;height:auto;vertical-align:-0.191em"> We thus obtain the approximate value <img class="inline-scan" src="../../scans/p0479/i011.png" alt="Original inline notation, page 454" width="451" height="73" style="width:5.254em;height:auto;vertical-align:-0.151em"> with an error less than <img class="inline-scan" src="../../scans/p0479/i012.png" alt="Original inline notation, page 454" width="244" height="61" style="width:2.843em;height:auto;vertical-align:-0.023em">

<img class="inline-scan" src="../scans/reflow-bands/p0479/b005-0.png" alt="Printed notation, page 454" width="61" height="63" style="width:0.706em;height:auto;vertical-align:-0.016em"> <em>Expansion</em> <img class="inline-scan" src="../scans/reflow-bands/p0479/b005-1.png" alt="Printed notation, page 454" width="1018" height="81" style="width:11.785em;height:auto;vertical-align:-0.225em">

For the functions <img class="inline-scan" src="../../scans/p0479/i013.png" alt="Original inline notation, page 454" width="941" height="75" style="width:10.963em;height:auto;vertical-align:-0.175em"> we find the following formulas:

[![Original typesetting, page 454](../scans/reflow-bands/p0479/b006-0.png)](../scans/reflow-bands/p0479/b006-0.png)

Thus in the approximating polynomials in <i>x</i> for <img class="inline-scan" src="../scans/reflow-inline/p0479/i014-3.png" alt="Original inline notation, page 454" width="161" height="75" style="width:1.876em;height:auto;vertical-align:-0.140em"> and <img class="inline-scan" src="../scans/reflow-inline/p0479/i014-5.png" alt="Original inline notation, page 454" width="227" height="75" style="width:2.645em;height:auto;vertical-align:-0.140em"> the coefficients of the even powers of <img class="inline-scan" src="../../scans/p0479/i015.png" alt="Original inline notation, page 454" width="41" height="39" style="width:0.478em;height:auto;vertical-align:0.023em"> will vanish, whereas in those for <img class="inline-scan" src="../scans/reflow-inline/p0479/i016-2.png" alt="Original inline notation, page 454" width="178" height="63" style="width:2.074em;height:auto;vertical-align:-0.023em"> and <img class="inline-scan" src="../scans/reflow-inline/p0479/i016-4.png" alt="Original inline notation, page 454" width="222" height="63" style="width:2.586em;height:auto;vertical-align:-0.023em"> the coefficients of the odd powers vanish.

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

[![Original typesetting, page 455](../scans/reflow-bands/p0480/b003-0.png)](../scans/reflow-bands/p0480/b003-0.png)

The last two may also be obtained formally from the series for <img class="inline-scan" src="../scans/reflow-bands/p0480/b003-1.png" alt="Printed notation, page 455" width="67" height="60" style="width:0.804em;height:auto;vertical-align:-0.005em"> in accordance with the definitions of the hyperbolic functions (see <img class="inline-scan" src="../scans/p0480/i009.png" alt="Original inline notation, page 455" width="262" height="85" style="width:3.144em;height:auto;vertical-align:-0.264em">

<a id="page-481"></a>

## Page 456

[Original page](../../scans/p0481.png)

<i>c</i>. <i>The Binomial Series</i>

We pass over the Taylor series for the functions <img class="inline-scan" src="../../scans/p0481/i002.png" alt="Original inline notation, page 456" width="389" height="86" style="width:4.668em;height:auto;vertical-align:-0.276em"> and are <img class="inline-scan" src="../../scans/p0481/i003.png" alt="Original inline notation, page 456" width="173" height="53" style="width:2.076em;height:auto;vertical-align:-0.036em"> already treated directly in Section <img class="inline-scan" src="../../scans/p0481/i004.png" alt="Original inline notation, page 456" width="118" height="61" style="width:1.416em;height:auto;vertical-align:-0.012em"> We shall, however, take up the generalization of the binomial theorem for arbitrary exponents, which was one of the most spectacular of Newton's mathematical discoveries. We wish to expand the <img class="inline-scan" src="../scans/reflow-bands/p0481/b001-0.png" alt="Printed notation, page 456" width="881" height="82" style="width:10.572em;height:auto;vertical-align:-0.208em"> in a Taylor series where <img class="inline-scan" src="../scans/reflow-bands/p0481/b001-1.png" alt="Printed notation, page 456" width="510" height="72" style="width:6.120em;height:auto;vertical-align:-0.149em"> is an arbitrary number, positive or negative, rational or irrational. The function <img class="inline-scan" src="../scans/reflow-bands/p0481/b001-2.png" alt="Printed notation, page 456" width="294" height="81" style="width:3.528em;height:auto;vertical-align:-0.221em"> is chosen instead of <img class="inline-scan" src="../scans/reflow-bands/p0481/b001-3.png" alt="Printed notation, page 456" width="75" height="57" style="width:0.900em;height:auto;vertical-align:-0.017em"> since for the latter at the point <img class="inline-scan" src="../scans/reflow-inline/p0481/i007-2.png" alt="Original printed text, page 456" width="208" height="84" style="width:2.496em;height:auto;vertical-align:-0.276em"> it is not true that all the deriv- atives are continuous, except in the trivial case of nonnegative integral values of <img class="inline-scan" src="../../scans/p0481/i010.png" alt="Original inline notation, page 456" width="60" height="40" style="width:0.720em;height:auto;vertical-align:-0.048em"> We first calculate the derivatives of <img class="inline-scan" src="../scans/reflow-inline/p0481/i011-1.png" alt="Original inline notation, page 456" width="171" height="85" style="width:2.052em;height:auto;vertical-align:-0.288em"> obtaining

[![Original typesetting on page 456, passage 2](../../scans/p0481/b002.png)](../../scans/p0481/b002.png)

In particular, for <img class="inline-scan" src="../../scans/p0481/i012.png" alt="Original inline notation, page 456" width="209" height="60" style="width:2.508em;height:auto;vertical-align:0.000em"> we have

[![Original typesetting on page 456, passage 3](../../scans/p0481/b003.png)](../../scans/p0481/b003.png)

Taylor's theorem then states

[![Original typesetting on page 456, passage 4](../../scans/p0481/b004.png)](../../scans/p0481/b004.png)

*Convergence*

We must yet discuss the remainder. This problem is not very difficult, but nonetheless is not quite so simple as the cases previously treated. We shall obtain an estimate for the remainder both directly and also as a special case of a general result of Section <img class="inline-scan" src="../../scans/p0481/i013.png" alt="Original inline notation, page 456" width="146" height="63" style="width:1.752em;height:auto;vertical-align:-0.024em"> This will permit us to conclude that whenever <img class="inline-scan" src="../scans/reflow-inline/p0481/i016-2.png" alt="Original printed text, page 456" width="265" height="76" style="width:3.180em;height:auto;vertical-align:-0.156em"> the remainder <img class="inline-scan" src="../scans/reflow-inline/p0481/i017-2.png" alt="Original printed text, page 456" width="90" height="79" style="width:1.080em;height:auto;vertical-align:-0.204em"> for the binomial expansion tends to zero. Thus the expression <img class="inline-scan" src="../scans/reflow-bands/p0481/b005-0.png" alt="Printed notation, page 456" width="294" height="80" style="width:3.528em;height:auto;vertical-align:-0.221em"> may be expanded in the infinite binomial series

[![Original typesetting on page 456, passage 6](../../scans/p0481/b006.png)](../../scans/p0481/b006.png)

<a id="page-482"></a>

## Page 457

[Original page](../../scans/p0482.png)

where for brevity we have introduced the general binomial coefficients

[![Original typesetting, page 457](../scans/reflow-bands/p0482/b001-0.png)](../scans/reflow-bands/p0482/b001-0.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0482/b001-1.png" alt="Printed notation, page 457" width="468" height="75" style="width:5.616em;height:auto;vertical-align:-0.184em"> we make use of Cauchy's form of the remainder

[![Original typesetting, page 457](../scans/reflow-bands/p0482/b001-2.png)](../scans/reflow-bands/p0482/b001-2.png)

for all sufficiently large <img class="inline-scan" src="../scans/reflow-bands/p0482/b001-3.png" alt="Printed notation, page 457" width="86" height="56" style="width:1.032em;height:auto;vertical-align:-0.172em"> say for <img class="inline-scan" src="../scans/reflow-bands/p0482/b001-4.png" alt="Printed notation, page 457" width="273" height="69" style="width:3.276em;height:auto;vertical-align:-0.112em"> Thus for <img class="inline-scan" src="../scans/reflow-bands/p0482/b001-5.png" alt="Printed notation, page 457" width="240" height="68" style="width:2.880em;height:auto;vertical-align:-0.100em">

[![Original typesetting, page 457](../scans/reflow-bands/p0482/b001-6.png)](../scans/reflow-bands/p0482/b001-6.png)

A slightly more general formula gives an expression for <img class="inline-scan" src="../scans/reflow-bands/p0482/b001-7.png" alt="Printed notation, page 457" width="312" height="81" style="width:3.744em;height:auto;vertical-align:-0.232em"> We only have to factor out <img class="inline-scan" src="../scans/p0482/i001.png" alt="Original inline notation, page 457" width="71" height="60" style="width:0.852em;height:auto;vertical-align:-0.036em"> and apply the binomial expansion with <img class="inline-scan" src="../scans/reflow-bands/p0482/b002-0.png" alt="Printed notation, page 457" width="280" height="85" style="width:3.360em;height:auto;vertical-align:-0.197em"> to obtain for <img class="inline-scan" src="../scans/reflow-bands/p0482/b002-1.png" alt="Printed notation, page 457" width="648" height="79" style="width:7.776em;height:auto;vertical-align:-0.173em">

[![Original typesetting, page 457](../scans/reflow-bands/p0482/b002-2.png)](../scans/reflow-bands/p0482/b002-2.png)

### 5.6 Geometrical Applications {#chapter-05-s6}

The behavior of a function <img class="inline-scan" src="../../scans/p0482/i002.png" alt="Original inline notation, page 457" width="149" height="78" style="width:1.788em;height:auto;vertical-align:-0.216em"> in a neighborhood of the point <img class="inline-scan" src="../scans/reflow-inline/p0482/i003-1.png" alt="Original printed text, page 457" width="229" height="73" style="width:2.748em;height:auto;vertical-align:-0.144em"> or the behavior of a given curve in a neighborhood of one of

<a id="page-483"></a>

## Page 458

[Original page](../../scans/p0483.png)

its points, can be described in detail by means of Taylor's theorem, since this theorem permits us to resolve the increment of the function on passing to a neighboring point <img class="inline-scan" src="../scans/reflow-bands/p0483/b001-0.png" alt="Printed notation, page 458" width="378" height="75" style="width:4.491em;height:auto;vertical-align:-0.124em"> into a sum of quantities of the first order, second order, etc., in <img class="inline-scan" src="../../scans/p0483/i001.png" alt="Original inline notation, page 458" width="60" height="65" style="width:0.713em;height:auto;vertical-align:-0.024em">

<i>a</i>. <i>Contact of Curves</i>

[![Original typesetting on page 458, passage 2](../../scans/p0483/b002.png)](../../scans/p0483/b002.png)

*Contact of Higher Order*

[![Original typesetting on page 458, passage 3](../../scans/p0483/b003.png)](../../scans/p0483/b003.png)

If at a point <img class="inline-scan" src="../../scans/p0483/i003.png" alt="Original inline notation, page 458" width="229" height="56" style="width:2.721em;height:auto;vertical-align:-0.166em"> two curves <img class="inline-scan" src="../scans/reflow-inline/p0483/i004-1.png" alt="Original inline notation, page 458" width="301" height="86" style="width:3.576em;height:auto;vertical-align:-0.261em"> and <img class="inline-scan" src="../scans/reflow-inline/p0483/i004-3.png" alt="Original inline notation, page 458" width="303" height="86" style="width:3.600em;height:auto;vertical-align:-0.261em"> intersect and have a common tangent, we say that the curves touch one another or have contact of the first order. In this case the Taylor expansions of the <img class="inline-scan" src="../scans/reflow-bands/p0483/b004-0.png" alt="Printed notation, page 458" width="1133" height="88" style="width:13.461em;height:auto;vertical-align:-0.266em"> have the same terms of zero order and first order in <img class="inline-scan" src="../../scans/p0483/i005.png" alt="Original inline notation, page 458" width="59" height="65" style="width:0.701em;height:auto;vertical-align:-0.036em"> If, in addition, at the point <img class="inline-scan" src="../../scans/p0483/i006.png" alt="Original inline notation, page 458" width="208" height="42" style="width:2.471em;height:auto;vertical-align:-0.012em"> the second derivatives of <i>f</i>(<i>x</i>) and <i>g</i>(<i>x</i>) are also equal to each other, we say that the curves have contact of the second order. Then the terms of second order in the Taylor expansions of <i>f</i> and <i>g</i> will also agree. If we assume that both functions have continuous derivatives of at least the third order, then the difference

[![Original typesetting on page 458, passage 5](../../scans/p0483/b005.png)](../../scans/p0483/b005.png)

can be expressed in the form

[![Original typesetting on page 458, passage 6](../../scans/p0483/b006.png)](../../scans/p0483/b006.png)

We can proceed in this way and consider the general case where the Taylor series for <i>f</i>(<i>x</i>) and <img class="inline-scan" src="../scans/reflow-inline/p0483/i009-3.png" alt="Original inline notation, page 458" width="144" height="85" style="width:1.711em;height:auto;vertical-align:-0.261em"> agree up to terms of the <img class="inline-scan" src="../scans/reflow-inline/p0483/i010-1.png" alt="Original inline notation, page 458" width="114" height="75" style="width:1.355em;height:auto;vertical-align:-0.143em"> order; that is,

[![Original typesetting, page 458](../scans/reflow-bands/p0483/b007-0.png)](../scans/reflow-bands/p0483/b007-0.png)

We assume that the <img class="inline-scan" src="../scans/reflow-bands/p0483/b007-1.png" alt="Printed notation, page 458" width="337" height="81" style="width:4.004em;height:auto;vertical-align:-0.207em"> derivatives are continuous. Under these conditions the curves defined by our two functions are said to have contact of the <img class="inline-scan" src="../../scans/p0483/i011.png" alt="Original inline notation, page 458" width="114" height="62" style="width:1.354em;height:auto;vertical-align:0.000em"> order at the point <img class="inline-scan" src="../../scans/p0483/i012.png" alt="Original inline notation, page 458" width="227" height="46" style="width:2.697em;height:auto;vertical-align:0.000em"> The difference of the two functions is then of the form

[![Original typesetting on page 458, passage 8](../../scans/p0483/b008.png)](../../scans/p0483/b008.png)

<a id="page-484"></a>

## Page 459

[Original page](../../scans/p0484.png)

where since <img class="inline-scan" src="../../scans/p0484/i001.png" alt="Original inline notation, page 459" width="367" height="76" style="width:4.276em;height:auto;vertical-align:-0.198em"> the quantity <img class="inline-scan" src="../../scans/p0484/i002.png" alt="Original inline notation, page 459" width="793" height="82" style="width:9.239em;height:auto;vertical-align:-0.233em"> tends to *f*<sup>(*n*+1)</sup>(*a*) − *g*<sup>(*n*+1)</sup>(*a*) as *h* tends to zero. We see from this formula that at the point of contact the difference *f*(*x*) − *g*(*x*) vanishes to at least the (*n* + 1)th order.

[![Figure 5.1](../scans/reflow-figures/0484-001-01.png)](../scans/reflow-figures/0484-001-01.png)

**Figure 5.1** Osculating parabolas of *e*<sup>*x*</sup>.

The Taylor polynomials defined by

[![Original typesetting on page 459, passage 2](../../scans/p0484/b002.png)](../../scans/p0484/b002.png)

are characterized geometrically as the "parabolas" of the <img class="inline-scan" src="../scans/reflow-inline/p0484/i003-1.png" alt="Original inline notation, page 459" width="115" height="64" style="width:1.340em;height:auto;vertical-align:-0.012em"> order having contact of the greatest possible order with the graph of the given function at the given point. Hence these parabolas are sometimes called *osculating parabolas.* (Only for <img class="inline-scan" src="../../scans/p0484/i004.png" alt="Original inline notation, page 459" width="207" height="60" style="width:2.412em;height:auto;vertical-align:0.012em"> are these curves <img class="inline-scan" src="../scans/p0484/i005.png" alt="Original inline notation, page 459" width="273" height="85" style="width:3.181em;height:auto;vertical-align:-0.256em"> <img class="inline-scan" src="../scans/p0484/i006.png" alt="Original inline notation, page 459" width="182" height="62" style="width:2.120em;height:auto;vertical-align:0.000em"> in the ordinary sense.)

For the function <img class="inline-scan" src="../scans/reflow-bands/p0484/b003-0.png" alt="Printed notation, page 459" width="573" height="87" style="width:6.676em;height:auto;vertical-align:-0.283em"> shows the first three osculating parabolas at the point <img class="inline-scan" src="../scans/reflow-inline/p0484/i008-2.png" alt="Original printed text, page 459" width="227" height="85" style="width:2.645em;height:auto;vertical-align:-0.268em">

<a id="page-485"></a>

## Page 460

[Original page](../../scans/p0485.png)

Two curves <img class="inline-scan" src="../scans/reflow-bands/p0485/b001-0.png" alt="Printed notation, page 460" width="826" height="87" style="width:9.814em;height:auto;vertical-align:-0.302em"> that have contact of the <img class="inline-scan" src="../scans/reflow-bands/p0485/b001-1.png" alt="Printed notation, page 460" width="116" height="64" style="width:1.378em;height:auto;vertical-align:-0.064em"> order at a point <img class="inline-scan" src="../../scans/p0485/i001.png" alt="Original inline notation, page 460" width="229" height="55" style="width:2.721em;height:auto;vertical-align:-0.154em"> might possibly have contact of an even higher order, that is, that the <img class="inline-scan" src="../scans/reflow-bands/p0485/b002-0.png" alt="Printed notation, page 460" width="1009" height="89" style="width:11.988em;height:auto;vertical-align:-0.338em"> might also be true. If this is not the case, that is, if <img class="inline-scan" src="../../scans/p0485/i002.png" alt="Original inline notation, page 460" width="736" height="87" style="width:8.745em;height:auto;vertical-align:-0.321em"> we say that the order of contact is exactly <img class="inline-scan" src="../../scans/p0485/i003.png" alt="Original inline notation, page 460" width="88" height="63" style="width:1.046em;height:auto;vertical-align:-0.012em">

*Contact of Even or Odd Order*

From our formulas as well as from intuition we can state a remarkable fact often unnoticed by beginners. Let the contact of two curves be exactly of even order; that is, an even number <img class="inline-scan" src="../../scans/p0485/i004.png" alt="Original inline notation, page 460" width="39" height="41" style="width:0.463em;height:auto;vertical-align:-0.024em"> of derivatives of the two functions have the same value at the point in question, whereas the <img class="inline-scan" src="../scans/reflow-bands/p0485/b003-0.png" alt="Printed notation, page 460" width="335" height="80" style="width:3.980em;height:auto;vertical-align:-0.206em"> derivatives differ. Then the preceding formulas show that

[![Original typesetting, page 460](../scans/reflow-bands/p0485/b003-1.png)](../scans/reflow-bands/p0485/b003-1.png)

values of <img class="inline-scan" src="../../scans/p0485/i005.png" alt="Original inline notation, page 460" width="38" height="62" style="width:0.451em;height:auto;vertical-align:0.000em"> and for numerically small negative values of <img class="inline-scan" src="../../scans/p0485/i006.png" alt="Original inline notation, page 460" width="58" height="63" style="width:0.689em;height:auto;vertical-align:-0.012em"> The two curves then *cross* at the point of contact. This occurs, for instance, in contact of the second order if the third derivatives have different values. In contrast, contact exactly of an odd order, for example, an

[![Original typesetting, page 460](../scans/reflow-bands/p0485/b004-0.png)](../scans/reflow-bands/p0485/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0485/b004-1.png" alt="Printed notation, page 460" width="309" height="89" style="width:3.671em;height:auto;vertical-align:-0.314em"> has the same sign for all numerically small values of <img class="inline-scan" src="../scans/reflow-bands/p0485/b004-2.png" alt="Printed notation, page 460" width="63" height="78" style="width:0.749em;height:auto;vertical-align:-0.195em"> positive or negative; the two curves therefore do not cross in a neighborhood of the point of contact. The simplest example is the contact of a curve with its tangent. The tangent can cross the curve only at points where the contact is at least of second order; it does actually cross the curve at points where the order of contact is even, for example, an ordinary point of inflection where <img class="inline-scan" src="../scans/reflow-bands/p0485/b005-0.png" alt="Printed notation, page 460" width="915" height="84" style="width:10.871em;height:auto;vertical-align:-0.231em"> At points where the order of contact is odd the tangent does not cross the curve, as for example, at an ordinary point of the curve where the second derivative is not zero, such as for the curve <img class="inline-scan" src="../../scans/p0485/i007.png" alt="Original inline notation, page 460" width="234" height="77" style="width:2.780em;height:auto;vertical-align:-0.178em"> at the origin.

We know from Chapter <img class="inline-scan" src="../../scans/p0485/i008.png" alt="Original inline notation, page 460" width="331" height="82" style="width:3.933em;height:auto;vertical-align:-0.273em"> that for the circle of curvature at the point <img class="inline-scan" src="../scans/reflow-bands/p0485/b007-0.png" alt="Printed notation, page 460" width="209" height="44" style="width:2.483em;height:auto;vertical-align:-0.029em"> given by the function <img class="inline-scan" src="../scans/reflow-bands/p0485/b007-1.png" alt="Printed notation, page 460" width="304" height="87" style="width:3.612em;height:auto;vertical-align:-0.290em"> in a neighborhood of the point <img class="inline-scan" src="../scans/reflow-bands/p0485/b007-2.png" alt="Printed notation, page 460" width="228" height="57" style="width:2.709em;height:auto;vertical-align:-0.183em"> we not only have <img class="inline-scan" src="../scans/reflow-bands/p0485/b007-3.png" alt="Printed notation, page 460" width="1063" height="90" style="width:12.630em;height:auto;vertical-align:-0.290em"> but also <img class="inline-scan" src="../scans/reflow-inline/p0485/i009-1.png" alt="Original printed text, page 460" width="487" height="89" style="width:5.786em;height:auto;vertical-align:-0.321em"> Hence the circle of curvature is at the same time the osculating circle at the point of the curve under discussion; that is, it is the circle which at that point has contact of the second order with the curve. In the limiting case of a point of inflection, or in general, of a point at which the curvature is zero and the radius of curvature is infinite, the circle of curvature degenerates into the tangent. In ordinary

[![Original typesetting on page 460, passage 8](../../scans/p0485/b008.png)](../../scans/p0485/b008.png)

<img class="inline-scan" src="../../scans/p0485/i013.png" alt="Original inline notation, page 460" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.245em"> That the order of contact of two curves is a genuine geometrical relation which is unaffected by change of axes is a <img class="inline-scan" src="../../scans/p0485/i014.png" alt="Original inline notation, page 460" width="109" height="53" style="width:1.486em;height:auto;vertical-align:0.000em"> which can be easily confirmed by means of the formulas for change of axes (see Chapter <img class="inline-scan" src="../../scans/p0485/i015.png" alt="Original inline notation, page 460" width="298" height="72" style="width:4.064em;height:auto;vertical-align:-0.286em">

<a id="page-486"></a>

## Page 461

[Original page](../../scans/p0486.png)

cases, when the contact at the point in question is not of an order higher than the second, the circle of curvature does not merely touch the curve, but also crosses it <img class="inline-scan" src="../scans/reflow-inline/p0486/i005-1.png" alt="Original inline notation, page 461" width="107" height="85" style="width:1.324em;height:auto;vertical-align:-0.297em"> Fig. <img class="inline-scan" src="../scans/reflow-inline/p0486/i005-3.png" alt="Original inline notation, page 461" width="461" height="85" style="width:5.703em;height:auto;vertical-align:-0.297em">

In conclusion it should be mentioned that sometimes contact of order exactly <img class="inline-scan" src="../../scans/p0486/i006.png" alt="Original inline notation, page 461" width="61" height="41" style="width:0.755em;height:auto;vertical-align:-0.025em"> is described by saying: the curves have <img class="inline-scan" src="../scans/reflow-inline/p0486/i007-1.png" alt="Original inline notation, page 461" width="222" height="85" style="width:2.746em;height:auto;vertical-align:-0.297em"> infinitely near points in common; of course, the precise meaning of such a statement obviously refers to a limiting process. If the curves have, in fact, <img class="inline-scan" src="../scans/reflow-bands/p0486/b001-0.png" alt="Printed notation, page 461" width="222" height="70" style="width:2.746em;height:auto;vertical-align:-0.116em"> distinct points <img class="inline-scan" src="../scans/reflow-bands/p0486/b001-1.png" alt="Printed notation, page 461" width="470" height="79" style="width:5.814em;height:auto;vertical-align:-0.215em"> in common and if we let all the points <img class="inline-scan" src="../../scans/p0486/i008.png" alt="Original inline notation, page 461" width="78" height="77" style="width:0.965em;height:auto;vertical-align:-0.235em"> tend to <img class="inline-scan" src="../../scans/p0486/i009.png" alt="Original inline notation, page 461" width="73" height="71" style="width:0.903em;height:auto;vertical-align:-0.173em"> if necessary modifying one of the curves, then the limiting position might be expected to be that of two curves with a contact of order <img class="inline-scan" src="../../scans/p0486/i010.png" alt="Original inline notation, page 461" width="80" height="41" style="width:0.989em;height:auto;vertical-align:-0.025em"> For example, if we draw a circle through three points <img class="inline-scan" src="../scans/reflow-bands/p0486/b002-0.png" alt="Printed notation, page 461" width="301" height="78" style="width:3.724em;height:auto;vertical-align:-0.239em"> on a curve <img class="inline-scan" src="../scans/reflow-bands/p0486/b002-1.png" alt="Printed notation, page 461" width="59" height="62" style="width:0.730em;height:auto;vertical-align:-0.029em"> and then let <img class="inline-scan" src="../scans/reflow-bands/p0486/b002-2.png" alt="Printed notation, page 461" width="338" height="80" style="width:4.181em;height:auto;vertical-align:-0.214em"> tend to <img class="inline-scan" src="../scans/reflow-bands/p0486/b002-3.png" alt="Printed notation, page 461" width="76" height="73" style="width:0.940em;height:auto;vertical-align:-0.165em"> it can be

[![Original typesetting, page 461](../scans/reflow-bands/p0486/b002-4.png)](../scans/reflow-bands/p0486/b002-4.png)

<img class="inline-scan" src="../../scans/p0486/i011.png" alt="Original inline notation, page 461" width="212" height="62" style="width:2.570em;height:auto;vertical-align:-0.036em"> *the Theory of Relative Maxima and Minima*

As we have already seen in Chapter <img class="inline-scan" src="../scans/reflow-bands/p0486/b003-0.png" alt="Printed notation, page 461" width="887" height="88" style="width:10.973em;height:auto;vertical-align:-0.313em"> whose first derivative vanishes at <img class="inline-scan" src="../scans/reflow-inline/p0486/i013-2.png" alt="Original printed text, page 461" width="225" height="75" style="width:2.783em;height:auto;vertical-align:-0.173em"> has a relative maximum at the point if <img class="inline-scan" src="../scans/reflow-bands/p0486/b004-0.png" alt="Printed notation, page 461" width="187" height="89" style="width:2.313em;height:auto;vertical-align:-0.313em"> is negative, a minimum if <img class="inline-scan" src="../scans/reflow-bands/p0486/b004-1.png" alt="Printed notation, page 461" width="185" height="89" style="width:2.289em;height:auto;vertical-align:-0.301em"> is positive. These conditions, therefore, are sufficient conditions for the occurrence of a maximum or minimum. They are by no means necessary; for in the case when <img class="inline-scan" src="../../scans/p0486/i016.png" alt="Original inline notation, page 461" width="352" height="81" style="width:4.355em;height:auto;vertical-align:-0.223em"> there are three possibilities open; at the point in question the function may have a maximum or a minimum or neither. Examples of the three possibilities are given by the functions <img class="inline-scan" src="../../scans/p0486/i017.png" alt="Original inline notation, page 461" width="626" height="78" style="width:7.744em;height:auto;vertical-align:-0.173em"> and <img class="inline-scan" src="../scans/reflow-inline/p0486/i018-2.png" alt="Original inline notation, page 461" width="236" height="78" style="width:2.920em;height:auto;vertical-align:-0.198em"> at the point <img class="inline-scan" src="../../scans/p0486/i019.png" alt="Original inline notation, page 461" width="226" height="61" style="width:2.796em;height:auto;vertical-align:-0.012em"> Taylor's theorem at once enables us to make a general statement of sufficient conditions for a maximum or a minimum. We need only to expand the <img class="inline-scan" src="../scans/reflow-bands/p0486/b005-0.png" alt="Printed notation, page 461" width="624" height="82" style="width:7.720em;height:auto;vertical-align:-0.214em"> in powers of <img class="inline-scan" src="../../scans/p0486/i020.png" alt="Original inline notation, page 461" width="69" height="74" style="width:0.854em;height:auto;vertical-align:-0.173em"> the essential point is then to find whether the first nonvanishing term contains an even or an odd power of <img class="inline-scan" src="../../scans/p0486/i021.png" alt="Original inline notation, page 461" width="58" height="63" style="width:0.718em;height:auto;vertical-align:-0.025em"> In the first case we have a maximum or a minimum depending on whether the coefficient of <img class="inline-scan" src="../../scans/p0486/i022.png" alt="Original inline notation, page 461" width="40" height="62" style="width:0.495em;height:auto;vertical-align:-0.037em"> is negative or positive; in the second case we have a horizontal inflectional tangent and neither maximum nor minimum. The reader may complete the argument for himself using the formula for the

[![Original typesetting on page 461, passage 6](../../scans/p0486/b006.png)](../../scans/p0486/b006.png)

<img class="inline-scan" src="../../scans/p0486/i023.png" alt="Original inline notation, page 461" width="19" height="30" style="width:0.278em;height:auto;vertical-align:0.249em"> The necessary and sufficient condition given previously <img class="inline-scan" src="../../scans/p0486/i024.png" alt="Original inline notation, page 461" width="256" height="73" style="width:3.746em;height:auto;vertical-align:-0.278em"> however, is more general and more convenient in applications: provided the first derivative <img class="inline-scan" src="../scans/reflow-bands/p0486/b007-0.png" alt="Printed notation, page 461" width="149" height="76" style="width:2.180em;height:auto;vertical-align:-0.356em"> vanishes at only a finite number of points, a necessary and sufficient <img class="inline-scan" src="../scans/reflow-bands/p0486/b007-1.png" alt="Printed notation, page 461" width="134" height="41" style="width:1.961em;height:auto;vertical-align:-0.019em"> dition for the occurrence of a maximum or minimum at one of these points is that the first derivative <img class="inline-scan" src="../scans/reflow-bands/p0486/b007-2.png" alt="Printed notation, page 461" width="147" height="75" style="width:2.151em;height:auto;vertical-align:-0.313em"> changes sign as the curve passes through the point.

<a id="page-487"></a>

## Page 462

[Original page](../../scans/p0487.png)

### Appendix I {#chapter-05-s7}

### A.I.1 Example of a Function Which Cannot Be Expanded in a Taylor Series {#chapter-05-s8}

The possibility of expressing a function by means of a Taylor series with remainder of <img class="inline-scan" src="../scans/reflow-bands/p0487/b003-0.png" alt="Printed notation, page 462" width="335" height="82" style="width:3.903em;height:auto;vertical-align:-0.214em"> order depends essentially on the <img class="inline-scan" src="../scans/reflow-bands/p0487/b003-1.png" alt="Printed notation, page 462" width="156" height="47" style="width:1.817em;height:auto;vertical-align:-0.075em"> tinuity and differentiability of the function at the point in question. For this reason <img class="inline-scan" src="../../scans/p0487/i001.png" alt="Original inline notation, page 462" width="172" height="84" style="width:2.004em;height:auto;vertical-align:-0.256em"> cannot be represented by a Taylor series in powers

[![Original typesetting on page 462, passage 4](../../scans/p0487/b004.png)](../../scans/p0487/b004.png)

In order that a function may be capable of being expanded in an infinite Taylor series, all its derivatives must necessarily exist at the point in question; however, this condition is by no means sufficient. A function for which all derivatives exist and are continuous throughout an interval still need not be capable of expansion in a Taylor series; that is, the remainder <img class="inline-scan" src="../../scans/p0487/i002.png" alt="Original inline notation, page 462" width="95" height="76" style="width:1.107em;height:auto;vertical-align:-0.221em"> in Taylor's theorem may fail to tend to zero as <img class="inline-scan" src="../../scans/p0487/i003.png" alt="Original inline notation, page 462" width="42" height="41" style="width:0.489em;height:auto;vertical-align:-0.012em"> increases, no matter how small the interval is, in which we want to expand the function.

An important simple example of this phenomenon is the function

[![Original typesetting on page 462, passage 5](../../scans/p0487/b005.png)](../../scans/p0487/b005.png)

which we have already considered in the Appendix to Chapter <img class="inline-scan" src="../../scans/p0487/i004.png" alt="Original inline notation, page 462" width="60" height="74" style="width:0.699em;height:auto;vertical-align:-0.175em"> <img class="inline-scan" src="../scans/p0487/i005.png" alt="Original inline notation, page 462" width="247" height="82" style="width:2.878em;height:auto;vertical-align:-0.268em"> This function and all its derivatives are continuous in every interval, even at <img class="inline-scan" src="../../scans/p0487/i006.png" alt="Original inline notation, page 462" width="228" height="78" style="width:2.656em;height:auto;vertical-align:-0.210em"> and as we have seen, at this point all the derivatives vanish, that <img class="inline-scan" src="../scans/reflow-inline/p0487/i008-2.png" alt="Original printed text, page 462" width="488" height="81" style="width:5.685em;height:auto;vertical-align:-0.221em"> for every value <img class="inline-scan" src="../scans/reflow-inline/p0487/i009-2.png" alt="Original printed text, page 462" width="155" height="86" style="width:1.806em;height:auto;vertical-align:-0.303em"> (Geometrically, this means that the line <img class="inline-scan" src="../scans/reflow-inline/p0487/i011-2.png" alt="Original printed text, page 462" width="207" height="76" style="width:2.412em;height:auto;vertical-align:-0.175em"> has <i>contact of infinite</i> <i>order</i> with the curve of the function at the point <img class="inline-scan" src="../scans/reflow-inline/p0487/i015-2.png" alt="Original printed text, page 462" width="255" height="85" style="width:2.971em;height:auto;vertical-align:-0.268em"> Hence in the Taylor expansion

[![Original typesetting on page 462, passage 6](../../scans/p0487/b006.png)](../../scans/p0487/b006.png)

all the coefficients of the approximating polynomials <img class="inline-scan" src="../scans/reflow-inline/p0487/i017-1.png" alt="Original inline notation, page 462" width="182" height="80" style="width:2.121em;height:auto;vertical-align:-0.198em"> vanish, no matter what value is chosen for <img class="inline-scan" src="../../scans/p0487/i018.png" alt="Original inline notation, page 462" width="59" height="41" style="width:0.687em;height:auto;vertical-align:-0.012em"> Thus the remainder remains equal to the function itself, and thus, except for <img class="inline-scan" src="../scans/reflow-inline/p0487/i021-2.png" alt="Original printed text, page 462" width="226" height="84" style="width:2.633em;height:auto;vertical-align:-0.268em"> can not approach

[![Original typesetting on page 462, passage 7](../../scans/p0487/b007.png)](../../scans/p0487/b007.png)

Incidentally, this function is useful for the construction of functions exhibiting intuitively unexpected phenomena. For example,

[![Original typesetting on page 462, passage 8](../../scans/p0487/b008.png)](../../scans/p0487/b008.png)

<a id="page-488"></a>

## Page 463

[Original page](../../scans/p0488.png)

supplemented by <img class="inline-scan" src="../scans/reflow-inline/p0488/i002-2.png" alt="Original printed text, page 463" width="292" height="82" style="width:3.504em;height:auto;vertical-align:-0.300em"> is again a function with derivatives of all orders, all of which vanish at <img class="inline-scan" src="../scans/reflow-bands/p0488/b001-0.png" alt="Printed notation, page 463" width="222" height="68" style="width:2.664em;height:auto;vertical-align:-0.149em"> the graph of <img class="inline-scan" src="../scans/reflow-bands/p0488/b001-1.png" alt="Printed notation, page 463" width="284" height="82" style="width:3.408em;height:auto;vertical-align:-0.269em"> near <img class="inline-scan" src="../scans/reflow-bands/p0488/b001-2.png" alt="Printed notation, page 463" width="212" height="70" style="width:2.544em;height:auto;vertical-align:-0.149em"> intersects the <img class="inline-scan" src="../scans/reflow-inline/p0488/i006-2.png" alt="Original inline notation, page 463" width="192" height="59" style="width:2.304em;height:auto;vertical-align:-0.084em"> infinitely many times, and oscillates infinitely often.

### A.I.2 Zeros and Infinities of Functions {#chapter-05-s9}

<i>a</i>. <i>Zeros of</i> <i>Order</i> <i>n</i>

The Taylor expansion of a <img class="inline-scan" src="../../scans/p0488/i009.png" alt="Original inline notation, page 463" width="450" height="85" style="width:5.400em;height:auto;vertical-align:-0.264em"> allows us to characterize the order to which a function vanishes at a point <img class="inline-scan" src="../scans/reflow-inline/p0488/i011-2.png" alt="Original printed text, page 463" width="228" height="83" style="width:2.736em;height:auto;vertical-align:-0.240em"> We say that a <img class="inline-scan" src="../../scans/p0488/i013.png" alt="Original inline notation, page 463" width="453" height="85" style="width:5.436em;height:auto;vertical-align:-0.300em"> has an exact <img class="inline-scan" src="../../scans/p0488/i014.png" alt="Original inline notation, page 463" width="208" height="61" style="width:2.496em;height:auto;vertical-align:-0.012em"> zero at <img class="inline-scan" src="../../scans/p0488/i015.png" alt="Original inline notation, page 463" width="207" height="42" style="width:2.484em;height:auto;vertical-align:0.000em"> or that it vanishes there

[![Original typesetting on page 463, passage 2](../../scans/p0488/b002.png)](../../scans/p0488/b002.png)

and <img class="inline-scan" src="../scans/reflow-inline/p0488/i016-2.png" alt="Original inline notation, page 463" width="427" height="86" style="width:5.124em;height:auto;vertical-align:-0.324em"> We expressly assume that in the neighborhood the function has continuous derivatives at least to the <img class="inline-scan" src="../../scans/p0488/i017.png" alt="Original inline notation, page 463" width="113" height="62" style="width:1.356em;height:auto;vertical-align:-0.012em"> order. By our definition we imply that the Taylor series for the function in the neighborhood of the point can be written in the form

[![Original typesetting on page 463, passage 3](../../scans/p0488/b003.png)](../../scans/p0488/b003.png)

defined in Chapter <img class="inline-scan" src="../../scans/p0488/i018.png" alt="Original inline notation, page 463" width="323" height="83" style="width:3.876em;height:auto;vertical-align:-0.276em">

Similarly, expanding the derivatives <img class="inline-scan" src="../scans/reflow-bands/p0488/b004-0.png" alt="Printed notation, page 463" width="856" height="93" style="width:10.272em;height:auto;vertical-align:-0.328em"> by Taylor's theorem with the Lagrange form of the remainder, we obtain a series of expressions

[![Original typesetting on page 463, passage 5](../../scans/p0488/b005.png)](../../scans/p0488/b005.png)

in all of which the factors <img class="inline-scan" src="../scans/reflow-inline/p0488/i019-1.png" alt="Original inline notation, page 463" width="36" height="88" style="width:0.432em;height:auto;vertical-align:-0.312em"> <i>may</i> *be different,* whereas the factors <img class="inline-scan" src="../scans/reflow-bands/p0488/b006-0.png" alt="Printed notation, page 463" width="510" height="78" style="width:6.120em;height:auto;vertical-align:-0.233em"> tend <em>continuously</em> to <img class="inline-scan" src="../scans/reflow-bands/p0488/b006-1.png" alt="Printed notation, page 463" width="588" height="86" style="width:7.056em;height:auto;vertical-align:-0.293em"> Hence <img class="inline-scan" src="../scans/reflow-bands/p0488/b006-2.png" alt="Printed notation, page 463" width="382" height="89" style="width:4.584em;height:auto;vertical-align:-0.317em">

[![Original typesetting, page 463](../scans/reflow-bands/p0488/b006-3.png)](../scans/reflow-bands/p0488/b006-3.png)

In these formulas, of course, the assumption is made that <img class="inline-scan" src="../../scans/p0488/i020.png" alt="Original inline notation, page 463" width="151" height="86" style="width:1.812em;height:auto;vertical-align:-0.300em"> vanishes of order <img class="inline-scan" src="../../scans/p0488/i021.png" alt="Original inline notation, page 463" width="220" height="69" style="width:2.640em;height:auto;vertical-align:-0.180em">

<img class="inline-scan" src="../../scans/p0488/i022.png" alt="Original inline notation, page 463" width="60" height="61" style="width:0.727em;height:auto;vertical-align:0.012em"> *Infinity of Order* <img class="inline-scan" src="../../scans/p0488/i023.png" alt="Original inline notation, page 463" width="33" height="39" style="width:0.400em;height:auto;vertical-align:-0.012em">

If a function <img class="inline-scan" src="../../scans/p0488/i024.png" alt="Original inline notation, page 463" width="142" height="83" style="width:1.704em;height:auto;vertical-align:-0.216em"> is defined at all points in a neighborhood of the point <img class="inline-scan" src="../scans/reflow-bands/p0488/b007-0.png" alt="Printed notation, page 463" width="230" height="58" style="width:2.760em;height:auto;vertical-align:-0.136em"> except perhaps at <img class="inline-scan" src="../scans/reflow-bands/p0488/b007-1.png" alt="Printed notation, page 463" width="209" height="44" style="width:2.508em;height:auto;vertical-align:-0.004em"> itself, and if <img class="inline-scan" src="../scans/reflow-bands/p0488/b007-2.png" alt="Printed notation, page 463" width="596" height="90" style="width:7.152em;height:auto;vertical-align:-0.280em"> where at <img class="inline-scan" src="../scans/reflow-inline/p0488/i025-2.png" alt="Original printed text, page 463" width="209" height="64" style="width:2.508em;height:auto;vertical-align:-0.012em"> the numerator does not vanish, but the denominator

<a id="page-489"></a>

## Page 464

[Original page](../../scans/p0489.png)

possesses a <img class="inline-scan" src="../../scans/p0489/i001.png" alt="Original inline notation, page 464" width="199" height="73" style="width:2.412em;height:auto;vertical-align:-0.182em"> zero, we say that the function <img class="inline-scan" src="../../scans/p0489/i002.png" alt="Original inline notation, page 464" width="140" height="84" style="width:1.697em;height:auto;vertical-align:-0.255em"> becomes infinite of the <img class="inline-scan" src="../scans/reflow-bands/p0489/b001-0.png" alt="Printed notation, page 464" width="108" height="63" style="width:1.309em;height:auto;vertical-align:-0.016em"> order at the point <img class="inline-scan" src="../scans/reflow-bands/p0489/b001-1.png" alt="Printed notation, page 464" width="227" height="56" style="width:2.752em;height:auto;vertical-align:-0.174em"> If at the point <img class="inline-scan" src="../scans/reflow-bands/p0489/b001-2.png" alt="Printed notation, page 464" width="210" height="44" style="width:2.545em;height:auto;vertical-align:-0.016em"> the numerator

[![Original typesetting, page 464](../scans/reflow-bands/p0489/b001-3.png)](../scans/reflow-bands/p0489/b001-3.png)

These definitions are in agreement with the conventions already laid down <img class="inline-scan" src="../scans/reflow-inline/p0489/i003-2.png" alt="Original inline notation, page 464" width="107" height="78" style="width:1.297em;height:auto;vertical-align:-0.218em"> Section <img class="inline-scan" src="../scans/reflow-inline/p0489/i003-4.png" alt="Original inline notation, page 464" width="126" height="78" style="width:1.527em;height:auto;vertical-align:-0.218em"> regarding the behavior of a function.

### A.I.3 Indeterminate Expressions {#chapter-05-s10}

We now discuss in a more precise manner, the *"indeterminate*

[![Original typesetting on page 464, passage 2](../../scans/p0489/b002.png)](../../scans/p0489/b002.png)

vanish at the same point <img class="inline-scan" src="../scans/reflow-inline/p0489/i005-2.png" alt="Original printed text, page 464" width="227" height="85" style="width:2.751em;height:auto;vertical-align:-0.291em"> such as the function <img class="inline-scan" src="../scans/reflow-inline/p0489/i006-2.png" alt="Original printed text, page 464" width="285" height="89" style="width:3.454em;height:auto;vertical-align:-0.303em"> at <img class="inline-scan" src="../scans/reflow-inline/p0489/i006-4.png" alt="Original printed text, page 464" width="227" height="89" style="width:2.751em;height:auto;vertical-align:-0.303em"> We shall always assign to such functions the value

[![Original typesetting on page 464, passage 3](../../scans/p0489/b003.png)](../../scans/p0489/b003.png)

provided this limit exists.

These limiting values can be characterized by a simple rule, known <img class="inline-scan" src="../scans/p0489/i007.png" alt="Original inline notation, page 464" width="527" height="84" style="width:6.388em;height:auto;vertical-align:-0.255em"> *rule,* for which we assume that all derivatives <img class="inline-scan" src="../scans/p0489/i008.png" alt="Original inline notation, page 464" width="342" height="84" style="width:4.145em;height:auto;vertical-align:-0.267em"> that arise are continuous in an interval containing <img class="inline-scan" src="../../scans/p0489/i009.png" alt="Original inline notation, page 464" width="59" height="42" style="width:0.715em;height:auto;vertical-align:-0.036em"> We furthermore assume that the denominator <img class="inline-scan" src="../../scans/p0489/i010.png" alt="Original inline notation, page 464" width="139" height="83" style="width:1.685em;height:auto;vertical-align:-0.279em"> vanishes at <img class="inline-scan" src="../../scans/p0489/i011.png" alt="Original inline notation, page 464" width="207" height="42" style="width:2.509em;height:auto;vertical-align:-0.024em"> to an order <i>v</i> not higher than that of the numerator <img class="inline-scan" src="../scans/reflow-inline/p0489/i014-2.png" alt="Original printed text, page 464" width="169" height="83" style="width:2.049em;height:auto;vertical-align:-0.279em"> so that the function <img class="inline-scan" src="../scans/reflow-inline/p0489/i015-2.png" alt="Original printed text, page 464" width="154" height="85" style="width:1.867em;height:auto;vertical-align:-0.255em"> does not become infinite at <img class="inline-scan" src="../../scans/p0489/i016.png" alt="Original inline notation, page 464" width="225" height="43" style="width:2.727em;height:auto;vertical-align:-0.036em"> Then the rule states

[![Original typesetting on page 464, passage 4](../../scans/p0489/b004.png)](../../scans/p0489/b004.png)

By the definition of continuity, the function <img class="inline-scan" src="../../scans/p0489/i017.png" alt="Original inline notation, page 464" width="141" height="84" style="width:1.709em;height:auto;vertical-align:-0.255em"> is then continuous at <img class="inline-scan" src="../scans/reflow-inline/p0489/i018-2.png" alt="Original printed text, page 464" width="225" height="73" style="width:2.727em;height:auto;vertical-align:-0.158em"> and being continuous elsewhere, as long as <img class="inline-scan" src="../scans/reflow-inline/p0489/i021-2.png" alt="Original printed text, page 464" width="416" height="88" style="width:5.042em;height:auto;vertical-align:-0.303em"> is continuous in an interval about <img class="inline-scan" src="../../scans/p0489/i022.png" alt="Original inline notation, page 464" width="60" height="43" style="width:0.727em;height:auto;vertical-align:-0.036em">

The proof follows immediately from the results of <img class="inline-scan" src="../scans/reflow-inline/p0489/i023-1.png" alt="Original inline notation, page 464" width="155" height="85" style="width:1.879em;height:auto;vertical-align:-0.279em"> applying <img class="inline-scan" src="../scans/reflow-inline/p0489/i024-1.png" alt="Original printed text, page 464" width="307" height="86" style="width:3.721em;height:auto;vertical-align:-0.279em"> to both <img class="inline-scan" src="../scans/reflow-inline/p0489/i024-3.png" alt="Original printed text, page 464" width="58" height="86" style="width:0.703em;height:auto;vertical-align:-0.279em"> and <i>g</i>, we find the function <img class="inline-scan" src="../scans/reflow-inline/p0489/i025-2.png" alt="Original printed text, page 464" width="46" height="84" style="width:0.558em;height:auto;vertical-align:-0.267em"> is, in a neighborhood

[![Original typesetting on page 464, passage 5](../../scans/p0489/b005.png)](../../scans/p0489/b005.png)

whence the continuity of the numerator and denominator, and the nonvanishing of <img class="inline-scan" src="../scans/reflow-inline/p0489/i027-1.png" alt="Original inline notation, page 464" width="207" height="91" style="width:2.509em;height:auto;vertical-align:-0.279em"> yield <img class="inline-scan" src="../scans/reflow-inline/p0489/i027-3.png" alt="Original inline notation, page 464" width="153" height="91" style="width:1.854em;height:auto;vertical-align:-0.279em"> We can express the meaning of the last equations in the following way: if the numerator and denominator of a function <img class="inline-scan" src="../scans/reflow-bands/p0489/b006-0.png" alt="Printed notation, page 464" width="566" height="89" style="width:6.861em;height:auto;vertical-align:-0.284em"> both vanish at <img class="inline-scan" src="../scans/reflow-bands/p0489/b006-1.png" alt="Printed notation, page 464" width="228" height="55" style="width:2.764em;height:auto;vertical-align:-0.175em"> we can determine the limiting value as <img class="inline-scan" src="../../scans/p0489/i028.png" alt="Original inline notation, page 464" width="41" height="38" style="width:0.497em;height:auto;vertical-align:0.061em"> tends to <img class="inline-scan" src="../../scans/p0489/i029.png" alt="Original inline notation, page 464" width="41" height="41" style="width:0.497em;height:auto;vertical-align:-0.012em"> by differentiating the numerator and denominator an equal number of times until at least one of the derivatives is not zero at the point. <img class="inline-scan" src="../scans/p0489/i030.png" alt="Original inline notation, page 464" width="167" height="62" style="width:2.024em;height:auto;vertical-align:-0.012em"> encounter a nonvanishing derivative in the denominator before one appears in the numerator, the fraction

<a id="page-490"></a>

## Page 465

[Original page](../../scans/p0490.png)

[![Original typesetting on page 465, passage 1](../../scans/p0490/b001.png)](../../scans/p0490/b001.png)

tends to zero. If a nonvanishing derivative in the numerator is met before one in the denominator, the absolute value of the fraction

[![Original typesetting on page 465, passage 2](../scans/p0490/b002.png)](../scans/p0490/b002.png)

We thus have a method of evaluating the so-called "indeterminate expression" <img class="inline-scan" src="../scans/reflow-inline/p0490/i001-2.png" alt="Original inline notation, page 465" width="129" height="88" style="width:1.564em;height:auto;vertical-align:-0.279em"> that is, of determining the limiting value of a quotient in which the numerator and denominator tend to zero.

We can arrive at our results in a somewhat different way by basing

[![Original typesetting on page 465, passage 3](../../scans/p0490/b003.png)](../../scans/p0490/b003.png)

the proof on the generalized mean value theorem instead of on Taylor's theorem <img class="inline-scan" src="../scans/reflow-inline/p0490/i002-2.png" alt="Original inline notation, page 465" width="399" height="84" style="width:4.836em;height:auto;vertical-align:-0.291em"> Accordingly, if <img class="inline-scan" src="../../scans/p0490/i003.png" alt="Original inline notation, page 465" width="333" height="87" style="width:4.036em;height:auto;vertical-align:-0.279em"> in a neighborhood of the point <img class="inline-scan" src="../../scans/p0490/i004.png" alt="Original inline notation, page 465" width="61" height="55" style="width:0.739em;height:auto;vertical-align:-0.182em"> we have

[![Original typesetting on page 465, passage 4](../../scans/p0490/b004.png)](../../scans/p0490/b004.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0490/i005-2.png" alt="Original inline notation, page 465" width="35" height="64" style="width:0.424em;height:auto;vertical-align:-0.036em"> is the same in both numerator and denominator. Hence, in

[![Original typesetting, page 465](../scans/reflow-bands/p0490/b005-0.png)](../scans/reflow-bands/p0490/b005-0.png)

Here <img class="inline-scan" src="../scans/reflow-bands/p0490/b005-1.png" alt="Printed notation, page 465" width="37" height="65" style="width:0.448em;height:auto;vertical-align:-0.016em"> is a value in the interval <img class="inline-scan" src="../scans/reflow-bands/p0490/b005-2.png" alt="Printed notation, page 465" width="396" height="78" style="width:4.800em;height:auto;vertical-align:-0.174em"> and putting <img class="inline-scan" src="../scans/reflow-bands/p0490/b005-3.png" alt="Printed notation, page 465" width="274" height="79" style="width:3.321em;height:auto;vertical-align:-0.186em"> we

[![Original typesetting, page 465](../scans/reflow-bands/p0490/b005-4.png)](../scans/reflow-bands/p0490/b005-4.png)

it being assumed that the limit on the right exists.

<img class="inline-scan" src="../scans/reflow-bands/p0490/b006-0.png" alt="Printed notation, page 465" width="715" height="89" style="width:8.667em;height:auto;vertical-align:-0.296em"> we proceed in the same manner until we reach a first index <img class="inline-scan" src="../../scans/p0490/i006.png" alt="Original inline notation, page 465" width="48" height="57" style="width:0.582em;height:auto;vertical-align:-0.242em"> for which it is no longer true that simultaneously <img class="inline-scan" src="../../scans/p0490/i007.png" alt="Original inline notation, page 465" width="323" height="80" style="width:3.915em;height:auto;vertical-align:-0.206em">

[![Original typesetting on page 465, passage 7](../../scans/p0490/b007.png)](../../scans/p0490/b007.png)

an expression in which we include the case when both sides are infinite.

<em>Examples.</em> The following examples which are significant by themselves, illustrate the application of <img class="inline-scan" src="../scans/reflow-bands/p0490/b008-0.png" alt="Printed notation, page 465" width="433" height="87" style="width:5.248em;height:auto;vertical-align:-0.308em"> rule.

[![Original typesetting, page 465](../scans/reflow-bands/p0490/b008-1.png)](../scans/reflow-bands/p0490/b008-1.png)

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

and <i>g</i> have continuous derivatives of sufficiently high order.

It suffices for us to establish this fact in the case where <img class="inline-scan" src="../../scans/p0491/i006.png" alt="Original inline notation, page 466" width="47" height="63" style="width:0.548em;height:auto;vertical-align:-0.268em"> vanishes to

[![Original typesetting on page 466, passage 7](../../scans/p0491/b007.png)](../../scans/p0491/b007.png)

where again, both numerator and denominator vanish at <img class="inline-scan" src="../scans/reflow-inline/p0491/i010-2.png" alt="Original printed text, page 466" width="227" height="75" style="width:2.645em;height:auto;vertical-align:-0.151em"> since

[![Original typesetting on page 466, passage 8](../../scans/p0491/b008.png)](../../scans/p0491/b008.png)

applying our rule

[![Original typesetting, page 466](../scans/reflow-bands/p0491/b009-0.png)](../scans/reflow-bands/p0491/b009-0.png)

both of which again vanish at <img class="inline-scan" src="../scans/reflow-bands/p0491/b009-1.png" alt="Printed notation, page 466" width="228" height="45" style="width:2.656em;height:auto;vertical-align:-0.039em"> Applying <img class="inline-scan" src="../scans/reflow-bands/p0491/b009-2.png" alt="Printed notation, page 466" width="431" height="87" style="width:5.021em;height:auto;vertical-align:-0.283em"> rule once

more, as

[![Original typesetting, page 466](../scans/reflow-bands/p0491/b010-0.png)](../scans/reflow-bands/p0491/b010-0.png)

at <img class="inline-scan" src="../scans/reflow-bands/p0491/b010-1.png" alt="Printed notation, page 466" width="227" height="55" style="width:2.645em;height:auto;vertical-align:-0.155em"> we find that

[![Original typesetting, page 466](../scans/reflow-bands/p0491/b010-2.png)](../scans/reflow-bands/p0491/b010-2.png)

<a id="page-492"></a>

## Page 467

[Original page](../../scans/p0492.png)

and this limit is indeed the derivative of <img class="inline-scan" src="../scans/reflow-bands/p0492/b001-0.png" alt="Printed notation, page 467" width="512" height="88" style="width:6.024em;height:auto;vertical-align:-0.251em"> (see Chapter

[![Original typesetting, page 467](../scans/reflow-bands/p0492/b001-1.png)](../scans/reflow-bands/p0492/b001-1.png)

Similar rules for indefinite forms hold for <img class="inline-scan" src="../scans/reflow-inline/p0492/i001-1.png" alt="Original inline notation, page 467" width="266" height="78" style="width:3.130em;height:auto;vertical-align:-0.188em"> Thus let <i>f</i>(<i>x</i>) and

[![Original typesetting on page 467, passage 2](../../scans/p0492/b002.png)](../../scans/p0492/b002.png)

The proof follows again from the mean value theorem of differential calculus.

### ∗ A.I.4 The Convergence of the Taylor Series of a Function with Nonnegative Derivatives of All Orders {#chapter-05-s11}

We insert a general theorem concerning the convergence of Taylor's expansion for functions all of whose derivatives are nonnegative.

Consider the class <img class="inline-scan" src="../scans/p0492/i002.png" alt="Original inline notation, page 467" width="594" height="79" style="width:6.988em;height:auto;vertical-align:-0.212em"> differentiable to all orders on the closed interval <img class="inline-scan" src="../scans/p0492/i003.png" alt="Original inline notation, page 467" width="394" height="77" style="width:4.635em;height:auto;vertical-align:-0.200em"> all of whose derivatives are nonnegative on this interval:

[![Original typesetting on page 467, passage 5](../../scans/p0492/b005.png)](../../scans/p0492/b005.png)

We shall show: For every such function the corresponding Taylor expansion <img class="inline-scan" src="../scans/reflow-bands/p0492/b006-0.png" alt="Printed notation, page 467" width="392" height="88" style="width:4.612em;height:auto;vertical-align:-0.287em"> in powers of <img class="inline-scan" src="../scans/reflow-bands/p0492/b006-1.png" alt="Printed notation, page 467" width="43" height="64" style="width:0.506em;height:auto;vertical-align:-0.017em"> converges, and the series represents the value of <img class="inline-scan" src="../scans/reflow-bands/p0492/b006-2.png" alt="Printed notation, page 467" width="320" height="88" style="width:3.765em;height:auto;vertical-align:-0.287em"> when <img class="inline-scan" src="../scans/reflow-bands/p0492/b006-3.png" alt="Printed notation, page 467" width="615" height="74" style="width:7.235em;height:auto;vertical-align:-0.134em"> lie in the open interval

[![Original typesetting, page 467](../scans/reflow-bands/p0492/b006-4.png)](../scans/reflow-bands/p0492/b006-4.png)

For the proof we start with the observation <img class="inline-scan" src="../scans/p0492/i004.png" alt="Original inline notation, page 467" width="482" height="81" style="width:5.671em;height:auto;vertical-align:-0.188em"> by assumption and hence

[![Original typesetting, page 467](../scans/reflow-bands/p0492/b007-0.png)](../scans/reflow-bands/p0492/b007-0.png)

Moreover, for <img class="inline-scan" src="../scans/reflow-bands/p0492/b007-1.png" alt="Printed notation, page 467" width="588" height="75" style="width:6.918em;height:auto;vertical-align:-0.122em"> in the interval between <img class="inline-scan" src="../scans/reflow-bands/p0492/b007-2.png" alt="Printed notation, page 467" width="274" height="78" style="width:3.224em;height:auto;vertical-align:-0.146em"> we may

[![Original typesetting, page 467](../scans/reflow-bands/p0492/b007-3.png)](../scans/reflow-bands/p0492/b007-3.png)

Assume first that <img class="inline-scan" src="../scans/reflow-inline/p0492/i005-1.png" alt="Original inline notation, page 467" width="229" height="75" style="width:2.694em;height:auto;vertical-align:-0.153em"> or <img class="inline-scan" src="../scans/reflow-inline/p0492/i005-3.png" alt="Original inline notation, page 467" width="392" height="75" style="width:4.612em;height:auto;vertical-align:-0.153em"> Then all of the terms on the right-hand side are nonnegative <img class="inline-scan" src="../../scans/p0492/i006.png" alt="Original inline notation, page 467" width="22" height="37" style="width:0.259em;height:auto;vertical-align:0.306em"> and so each is not greater than the

[![Original typesetting on page 467, passage 8](../../scans/p0492/b008.png)](../../scans/p0492/b008.png)

<a id="page-493"></a>

## Page 468

[Original page](../../scans/p0493.png)

value of the left-hand side or than <i>M</i>; thus

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b001-0.png)](../scans/reflow-bands/p0493/b001-0.png)

For <img class="inline-scan" src="../scans/reflow-bands/p0493/b001-1.png" alt="Printed notation, page 468" width="204" height="74" style="width:2.444em;height:auto;vertical-align:-0.077em"> it follows that

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b001-2.png)](../scans/reflow-bands/p0493/b001-2.png)

Now, using Cauchy's formula <img class="inline-scan" src="../scans/reflow-bands/p0493/b001-3.png" alt="Printed notation, page 468" width="487" height="87" style="width:5.903em;height:auto;vertical-align:-0.308em"> for the remainder, we know there exists some <img class="inline-scan" src="../scans/p0493/i002.png" alt="Original inline notation, page 468" width="36" height="63" style="width:0.436em;height:auto;vertical-align:-0.024em"> in the interval <img class="inline-scan" src="../scans/p0493/i003.png" alt="Original inline notation, page 468" width="394" height="78" style="width:4.776em;height:auto;vertical-align:-0.218em"> such that

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b002-0.png)](../scans/reflow-bands/p0493/b002-0.png)

Since <img class="inline-scan" src="../scans/reflow-bands/p0493/b002-1.png" alt="Printed notation, page 468" width="556" height="77" style="width:6.739em;height:auto;vertical-align:-0.162em"> we may choose a positive number <img class="inline-scan" src="../scans/reflow-bands/p0493/b002-2.png" alt="Printed notation, page 468" width="54" height="66" style="width:0.655em;height:auto;vertical-align:-0.295em"> such that

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b002-3.png)](../scans/reflow-bands/p0493/b002-3.png)

We then have

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b003-0.png)](../scans/reflow-bands/p0493/b003-0.png)

We know (Chapter <img class="inline-scan" src="../scans/reflow-bands/p0493/b003-1.png" alt="Printed notation, page 468" width="307" height="84" style="width:3.721em;height:auto;vertical-align:-0.284em"> that <img class="inline-scan" src="../scans/reflow-bands/p0493/b003-2.png" alt="Printed notation, page 468" width="586" height="89" style="width:7.103em;height:auto;vertical-align:-0.296em"> tends to zero as

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b003-3.png)](../scans/reflow-bands/p0493/b003-3.png)

thus Taylor's series tends to the function <i>f</i> for <i>h</i> ≥ 0.

For negative <img class="inline-scan" src="../scans/p0493/i005.png" alt="Original inline notation, page 468" width="60" height="76" style="width:0.727em;height:auto;vertical-align:-0.145em"> the fact that <img class="inline-scan" src="../scans/p0493/i006.png" alt="Original inline notation, page 468" width="93" height="75" style="width:1.127em;height:auto;vertical-align:-0.218em"> tends to zero with increasing <img class="inline-scan" src="../scans/p0493/i007.png" alt="Original inline notation, page 468" width="38" height="41" style="width:0.461em;height:auto;vertical-align:0.000em"> follows by using the Lagrange form <img class="inline-scan" src="../scans/reflow-inline/p0493/i008-1.png" alt="Original inline notation, page 468" width="423" height="86" style="width:5.128em;height:auto;vertical-align:-0.279em"> for <img class="inline-scan" src="../scans/reflow-inline/p0493/i008-3.png" alt="Original inline notation, page 468" width="121" height="86" style="width:1.467em;height:auto;vertical-align:-0.279em">

[![Original typesetting on page 468, passage 4](../../scans/p0493/b004.png)](../../scans/p0493/b004.png)

Now <img class="inline-scan" src="../scans/reflow-inline/p0493/i009-2.png" alt="Original inline notation, page 468" width="200" height="80" style="width:2.424em;height:auto;vertical-align:-0.194em"> is nonnegative and <img class="inline-scan" src="../scans/p0493/i010.png" alt="Original inline notation, page 468" width="405" height="81" style="width:4.909em;height:auto;vertical-align:-0.218em"> is monotone nondecreasing. It follows then from the estimate <img class="inline-scan" src="../scans/reflow-bands/p0493/b005-0.png" alt="Printed notation, page 468" width="135" height="82" style="width:1.636em;height:auto;vertical-align:-0.210em"> used above that

[![Original typesetting, page 468](../scans/reflow-bands/p0493/b005-1.png)](../scans/reflow-bands/p0493/b005-1.png)

<a id="page-494"></a>

## Page 469

[Original page](../../scans/p0494.png)

[![Original typesetting on page 469, passage 1](../../scans/p0494/b001.png)](../../scans/p0494/b001.png)

We note that our result is still true if we assume the inequality <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-0.png" alt="Printed notation, page 469" width="395" height="83" style="width:4.740em;height:auto;vertical-align:-0.245em"> only for all sufficiently large <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-1.png" alt="Printed notation, page 469" width="55" height="54" style="width:0.660em;height:auto;vertical-align:-0.197em"> say for <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-2.png" alt="Printed notation, page 469" width="232" height="69" style="width:2.784em;height:auto;vertical-align:-0.137em"> for some integer <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-3.png" alt="Printed notation, page 469" width="83" height="73" style="width:0.996em;height:auto;vertical-align:-0.197em"> whereas when <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-4.png" alt="Printed notation, page 469" width="355" height="76" style="width:4.260em;height:auto;vertical-align:-0.197em"> sign <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-5.png" alt="Printed notation, page 469" width="300" height="82" style="width:3.600em;height:auto;vertical-align:-0.233em"> may be arbitrary. To prove this we need only replace the function <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-6.png" alt="Printed notation, page 469" width="58" height="80" style="width:0.696em;height:auto;vertical-align:-0.209em"> in our proof by the

[![Original typesetting, page 469](../scans/reflow-bands/p0494/b002-7.png)](../scans/reflow-bands/p0494/b002-7.png)

for <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-8.png" alt="Printed notation, page 469" width="85" height="61" style="width:1.020em;height:auto;vertical-align:-0.064em"> some positive constant. Then <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-9.png" alt="Printed notation, page 469" width="1125" height="88" style="width:13.500em;height:auto;vertical-align:-0.328em">

[![Original typesetting, page 469](../scans/reflow-bands/p0494/b002-10.png)](../scans/reflow-bands/p0494/b002-10.png)

<img class="inline-scan" src="../scans/reflow-bands/p0494/b002-11.png" alt="Printed notation, page 469" width="875" height="82" style="width:10.500em;height:auto;vertical-align:-0.281em"> Thus <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-12.png" alt="Printed notation, page 469" width="382" height="88" style="width:4.584em;height:auto;vertical-align:-0.341em"> for all <img class="inline-scan" src="../scans/reflow-bands/p0494/b002-13.png" alt="Printed notation, page 469" width="262" height="64" style="width:3.144em;height:auto;vertical-align:-0.077em"> is chosen sufficiently large. This proves that <img class="inline-scan" src="../scans/p0494/i001.png" alt="Original inline notation, page 469" width="142" height="84" style="width:1.704em;height:auto;vertical-align:-0.288em"> can be expanded in powers of <img class="inline-scan" src="../scans/p0494/i002.png" alt="Original inline notation, page 469" width="61" height="53" style="width:0.732em;height:auto;vertical-align:-0.144em"> and the same result follows then for the function <img class="inline-scan" src="../scans/p0494/i003.png" alt="Original inline notation, page 469" width="60" height="76" style="width:0.720em;height:auto;vertical-align:-0.204em"> which differs from <img class="inline-scan" src="../scans/p0494/i004.png" alt="Original inline notation, page 469" width="48" height="63" style="width:0.576em;height:auto;vertical-align:-0.276em"> only by a polynomial.

The theorem on the binomial series <img class="inline-scan" src="../../scans/p0494/i005.png" alt="Original inline notation, page 469" width="278" height="83" style="width:3.336em;height:auto;vertical-align:-0.276em"> is an immediate consequence of this result: We change the notation slightly and consider

[![Original typesetting on page 469, passage 3](../../scans/p0494/b003.png)](../../scans/p0494/b003.png)

of <img class="inline-scan" src="../scans/reflow-inline/p0494/i006-2.png" alt="Original inline notation, page 469" width="47" height="85" style="width:0.564em;height:auto;vertical-align:-0.228em"> are then given by

[![Original typesetting on page 469, passage 4](../../scans/p0494/b004.png)](../../scans/p0494/b004.png)

Since the binomial coefficients

[![Original typesetting on page 469, passage 5](../../scans/p0494/b005.png)](../../scans/p0494/b005.png)

the function <img class="inline-scan" src="../scans/reflow-inline/p0494/i007-1.png" alt="Original inline notation, page 469" width="140" height="83" style="width:1.680em;height:auto;vertical-align:-0.240em"> or <img class="inline-scan" src="../scans/reflow-inline/p0494/i007-3.png" alt="Original inline notation, page 469" width="213" height="83" style="width:2.556em;height:auto;vertical-align:-0.240em"> belongs to the class of functions with nonnegative derivatives from some order on when we limit <img class="inline-scan" src="../../scans/p0494/i008.png" alt="Original inline notation, page 469" width="41" height="38" style="width:0.492em;height:auto;vertical-align:0.024em"> to values

[![Original typesetting on page 469, passage 6](../../scans/p0494/b006.png)](../../scans/p0494/b006.png)

general theorem proves that

[![Original typesetting, page 469](../scans/reflow-bands/p0494/b007-0.png)](../scans/reflow-bands/p0494/b007-0.png)

If here we write <img class="inline-scan" src="../scans/reflow-bands/p0494/b007-1.png" alt="Printed notation, page 469" width="339" height="76" style="width:4.068em;height:auto;vertical-align:-0.173em"> we obtain the binomial expansion

[![Original typesetting, page 469](../scans/reflow-bands/p0494/b007-2.png)](../scans/reflow-bands/p0494/b007-2.png)

for any exponent <img class="inline-scan" src="../scans/reflow-bands/p0494/b007-3.png" alt="Printed notation, page 469" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.020em"> and any <img class="inline-scan" src="../scans/reflow-bands/p0494/b007-4.png" alt="Printed notation, page 469" width="43" height="40" style="width:0.516em;height:auto;vertical-align:0.032em"> with <img class="inline-scan" src="../scans/reflow-bands/p0494/b007-5.png" alt="Printed notation, page 469" width="465" height="71" style="width:5.580em;height:auto;vertical-align:-0.112em">

<a id="page-495"></a>

## Page 470

[Original page](../../scans/p0495.png)

### Appendix II Interpolation {#chapter-05-s12}

### ∗ A.II.1 The Problem of Interpolation. Uniqueness {#chapter-05-s13}

The Taylor polynomial <img class="inline-scan" src="../../scans/p0495/i001.png" alt="Original inline notation, page 470" width="182" height="80" style="width:2.162em;height:auto;vertical-align:-0.190em"> approximates the function <img class="inline-scan" src="../scans/p0495/i002.png" alt="Original inline notation, page 470" width="271" height="79" style="width:3.220em;height:auto;vertical-align:-0.214em"> such a way that the graphs of <i>f</i>(<i>x</i>) and <img class="inline-scan" src="../scans/reflow-inline/p0495/i003-3.png" alt="Original inline notation, page 470" width="184" height="80" style="width:2.186em;height:auto;vertical-align:-0.202em"> have contact of order <img class="inline-scan" src="../../scans/p0495/i004.png" alt="Original inline notation, page 470" width="41" height="42" style="width:0.487em;height:auto;vertical-align:-0.036em"> at a point <img class="inline-scan" src="../scans/reflow-bands/p0495/b003-0.png" alt="Printed notation, page 470" width="63" height="56" style="width:0.749em;height:auto;vertical-align:-0.136em"> or in such a way that <img class="inline-scan" src="../scans/reflow-bands/p0495/b003-1.png" alt="Printed notation, page 470" width="532" height="82" style="width:6.321em;height:auto;vertical-align:-0.231em"> coincide at <img class="inline-scan" src="../scans/reflow-bands/p0495/b003-2.png" alt="Printed notation, page 470" width="202" height="72" style="width:2.400em;height:auto;vertical-align:-0.147em"> points "infinitely near" to <img class="inline-scan" src="../../scans/p0495/i005.png" alt="Original inline notation, page 470" width="59" height="41" style="width:0.701em;height:auto;vertical-align:0.000em"> We might "resolve" the point with abscissa <img class="inline-scan" src="../scans/reflow-bands/p0495/b004-0.png" alt="Printed notation, page 470" width="44" height="44" style="width:0.523em;height:auto;vertical-align:0.019em"> into <img class="inline-scan" src="../scans/reflow-bands/p0495/b004-1.png" alt="Printed notation, page 470" width="203" height="70" style="width:2.412em;height:auto;vertical-align:-0.076em"> distinct points with abscissas <img class="inline-scan" src="../scans/reflow-bands/p0495/b004-2.png" alt="Printed notation, page 470" width="485" height="93" style="width:5.762em;height:auto;vertical-align:-0.219em"> and seek an approximation to <img class="inline-scan" src="../../scans/p0495/i006.png" alt="Original inline notation, page 470" width="151" height="79" style="width:1.794em;height:auto;vertical-align:-0.190em"> by a polynomial <img class="inline-scan" src="../../scans/p0495/i007.png" alt="Original inline notation, page 470" width="142" height="84" style="width:1.687em;height:auto;vertical-align:-0.238em"> of degree <i>n</i> which coincides with <img class="inline-scan" src="../../scans/p0495/i009.png" alt="Original inline notation, page 470" width="150" height="79" style="width:1.782em;height:auto;vertical-align:-0.178em"> at these points. This polynomial, as it turns out, is determined uniquely by a system of linear equations. By a passage to

[![Original typesetting on page 470, passage 5](../../scans/p0495/b005.png)](../../scans/p0495/b005.png)

"interpolation," that is, the approximation by polynomials coinciding with <img class="inline-scan" src="../../scans/p0495/i010.png" alt="Original inline notation, page 470" width="151" height="79" style="width:1.794em;height:auto;vertical-align:-0.178em"> in distinct points is of great importance in many applications. The following discussion will give a brief account of the theory of interpolation.

We consider the following problem: Determine a polynomial <img class="inline-scan" src="../scans/reflow-bands/p0495/b006-0.png" alt="Printed notation, page 470" width="403" height="87" style="width:4.788em;height:auto;vertical-align:-0.231em"> degree, so that it assumes at <img class="inline-scan" src="../scans/reflow-bands/p0495/b006-1.png" alt="Printed notation, page 470" width="202" height="71" style="width:2.400em;height:auto;vertical-align:-0.124em"> given distinct points <img class="inline-scan" src="../scans/reflow-bands/p0495/b006-2.png" alt="Printed notation, page 470" width="872" height="80" style="width:10.360em;height:auto;vertical-align:-0.146em"> given <img class="inline-scan" src="../scans/reflow-bands/p0495/b006-3.png" alt="Printed notation, page 470" width="710" height="82" style="width:8.436em;height:auto;vertical-align:-0.182em"> that is,

[![Original typesetting, page 470](../scans/reflow-bands/p0495/b006-4.png)](../scans/reflow-bands/p0495/b006-4.png)

If the <img class="inline-scan" src="../../scans/p0495/i011.png" alt="Original inline notation, page 470" width="380" height="79" style="width:4.515em;height:auto;vertical-align:-0.166em"> are the <img class="inline-scan" src="../scans/p0495/i012.png" alt="Original inline notation, page 470" width="582" height="80" style="width:6.915em;height:auto;vertical-align:-0.190em"> assumed by a given (possibly less elementary) function <img class="inline-scan" src="../../scans/p0495/i013.png" alt="Original inline notation, page 470" width="150" height="79" style="width:1.782em;height:auto;vertical-align:-0.178em"> at the points <img class="inline-scan" src="../../scans/p0495/i014.png" alt="Original inline notation, page 470" width="88" height="59" style="width:1.046em;height:auto;vertical-align:-0.202em"> then the polynomial <img class="inline-scan" src="../../scans/p0495/i015.png" alt="Original inline notation, page 470" width="140" height="84" style="width:1.663em;height:auto;vertical-align:-0.226em"> will be named the *interpolation polynomial* of <img class="inline-scan" src="../../scans/p0495/i016.png" alt="Original inline notation, page 470" width="114" height="62" style="width:1.354em;height:auto;vertical-align:-0.024em"> degree of the function <i>f</i>(<i>x</i>) for the points <img class="inline-scan" src="../scans/reflow-inline/p0495/i018-2.png" alt="Original printed text, page 470" width="505" height="84" style="width:6.000em;height:auto;vertical-align:-0.238em">

There can at most be one such polynomial of <img class="inline-scan" src="../../scans/p0495/i019.png" alt="Original inline notation, page 470" width="114" height="63" style="width:1.354em;height:auto;vertical-align:-0.036em"> degree, for if there were two different such polynomials <img class="inline-scan" src="../scans/reflow-inline/p0495/i020-1.png" alt="Original inline notation, page 470" width="141" height="85" style="width:1.675em;height:auto;vertical-align:-0.250em"> and <img class="inline-scan" src="../scans/reflow-inline/p0495/i020-3.png" alt="Original inline notation, page 470" width="163" height="85" style="width:1.937em;height:auto;vertical-align:-0.250em"> then their difference

[![Original typesetting, page 470](../scans/reflow-bands/p0495/b007-0.png)](../scans/reflow-bands/p0495/b007-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0495/b007-1.png" alt="Printed notation, page 470" width="397" height="76" style="width:4.717em;height:auto;vertical-align:-0.183em"> having <img class="inline-scan" src="../scans/reflow-bands/p0495/b007-2.png" alt="Printed notation, page 470" width="201" height="70" style="width:2.388em;height:auto;vertical-align:-0.124em"> distinct roots, which is not possible according to elementary <img class="inline-scan" src="../scans/reflow-bands/p0495/b007-3.png" alt="Printed notation, page 470" width="304" height="88" style="width:3.612em;height:auto;vertical-align:-0.266em">

We can prove the *uniqueness* of the interpolation polynomial by yet another method, based on the

<img class="inline-scan" src="../scans/reflow-bands/p0495/b008-0.png" alt="Printed notation, page 470" width="1345" height="80" style="width:16.469em;height:auto;vertical-align:-0.225em"> <em>function</em> <img class="inline-scan" src="../scans/reflow-bands/p0495/b008-1.png" alt="Printed notation, page 470" width="309" height="81" style="width:3.784em;height:auto;vertical-align:-0.225em"> <em>continuous</em> *derivatives of order up* <img class="inline-scan" src="../scans/p0495/i021.png" alt="Original inline notation, page 470" width="220" height="58" style="width:2.694em;height:auto;vertical-align:0.012em"> *an interval, and vanishes at least at* <img class="inline-scan" src="../scans/p0495/i022.png" alt="Original inline notation, page 470" width="201" height="70" style="width:2.461em;height:auto;vertical-align:-0.086em">

[![Original typesetting on page 470, passage 9](../../scans/p0495/b009.png)](../../scans/p0495/b009.png)

<img class="inline-scan" src="../../scans/p0495/i023.png" alt="Original inline notation, page 470" width="21" height="30" style="width:0.300em;height:auto;vertical-align:0.300em"> For we would have

[![Original typesetting, page 470](../scans/reflow-bands/p0495/b010-0.png)](../scans/reflow-bands/p0495/b010-0.png)

since <img class="inline-scan" src="../scans/reflow-bands/p0495/b010-1.png" alt="Printed notation, page 470" width="332" height="50" style="width:4.743em;height:auto;vertical-align:-0.162em"> are zeros of <img class="inline-scan" src="../scans/reflow-bands/p0495/b010-2.png" alt="Printed notation, page 470" width="158" height="65" style="width:2.257em;height:auto;vertical-align:-0.148em"> but then since <img class="inline-scan" src="../scans/reflow-bands/p0495/b010-3.png" alt="Printed notation, page 470" width="322" height="67" style="width:4.600em;height:auto;vertical-align:-0.162em">

[![Original typesetting, page 470](../scans/reflow-bands/p0495/b010-4.png)](../scans/reflow-bands/p0495/b010-4.png)

contrary to the distinctness of <img class="inline-scan" src="../scans/reflow-bands/p0495/b010-5.png" alt="Printed notation, page 470" width="453" height="51" style="width:6.471em;height:auto;vertical-align:-0.190em">

<a id="page-496"></a>

## Page 471

[Original page](../../scans/p0496.png)

*distinct points* <img class="inline-scan" src="../scans/p0496/i001.png" alt="Original inline notation, page 471" width="591" height="79" style="width:7.237em;height:auto;vertical-align:-0.196em"> *the interval, then there is* <i>a</i> <i>point</i> <img class="inline-scan" src="../scans/reflow-inline/p0496/i002-3.png" alt="Original inline notation, page 471" width="37" height="85" style="width:0.453em;height:auto;vertical-align:-0.269em"> <i>in the</i> <i>interior of the</i> <i>interval for which</i> <img class="inline-scan" src="../scans/reflow-inline/p0496/i004-2.png" alt="Original printed text, page 471" width="418" height="82" style="width:5.118em;height:auto;vertical-align:-0.233em">

<img class="inline-scan" src="../scans/p0496/i005.png" alt="Original inline notation, page 471" width="243" height="61" style="width:2.916em;height:auto;vertical-align:-0.012em"> The general theorem follows easily from the special case <img class="inline-scan" src="../../scans/p0496/i006.png" alt="Original inline notation, page 471" width="202" height="60" style="width:2.424em;height:auto;vertical-align:0.012em"> which is the Rolle theorem proved on <img class="inline-scan" src="../scans/p0496/i007.png" alt="Original inline notation, page 471" width="238" height="83" style="width:2.856em;height:auto;vertical-align:-0.288em"> Let the numbers <img class="inline-scan" src="../scans/p0496/i008.png" alt="Original inline notation, page 471" width="487" height="59" style="width:5.844em;height:auto;vertical-align:-0.168em"> be arranged in increasing order. Then by the mean value theorem (or by Rolle's theorem) the first derivative <img class="inline-scan" src="../../scans/p0496/i009.png" alt="Original inline notation, page 471" width="173" height="84" style="width:2.076em;height:auto;vertical-align:-0.228em"> must vanish at least once within each of the <img class="inline-scan" src="../scans/reflow-bands/p0496/b001-0.png" alt="Printed notation, page 471" width="62" height="55" style="width:0.744em;height:auto;vertical-align:-0.160em"> subintervals <img class="inline-scan" src="../scans/reflow-bands/p0496/b001-1.png" alt="Printed notation, page 471" width="326" height="85" style="width:3.912em;height:auto;vertical-align:-0.244em"> This same consideration applied to <img class="inline-scan" src="../../scans/p0496/i010.png" alt="Original inline notation, page 471" width="193" height="81" style="width:2.316em;height:auto;vertical-align:-0.192em"> and the intervals between its zeros tells

[![Original typesetting on page 471, passage 2](../../scans/p0496/b002.png)](../../scans/p0496/b002.png)

repeatedly, the assertion is proved.

We now apply this theorem to the difference

[![Original typesetting, page 471](../scans/reflow-bands/p0496/b003-0.png)](../scans/reflow-bands/p0496/b003-0.png)

which by assumption vanishes at <img class="inline-scan" src="../scans/reflow-bands/p0496/b003-1.png" alt="Printed notation, page 471" width="201" height="71" style="width:2.412em;height:auto;vertical-align:-0.113em"> points. We obtain a point <img class="inline-scan" src="../scans/reflow-bands/p0496/b003-2.png" alt="Printed notation, page 471" width="38" height="73" style="width:0.456em;height:auto;vertical-align:-0.125em"> at

[![Original typesetting, page 471](../scans/reflow-bands/p0496/b003-3.png)](../scans/reflow-bands/p0496/b003-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0496/b003-4.png" alt="Printed notation, page 471" width="190" height="81" style="width:2.280em;height:auto;vertical-align:-0.185em"> so that <img class="inline-scan" src="../scans/reflow-bands/p0496/b003-5.png" alt="Printed notation, page 471" width="237" height="82" style="width:2.844em;height:auto;vertical-align:-0.197em"> and the difference is a polynomial of at most degree

[![Original typesetting, page 471](../scans/reflow-bands/p0496/b003-6.png)](../scans/reflow-bands/p0496/b003-6.png)

Rolle, we obtain <img class="inline-scan" src="../scans/reflow-bands/p0496/b003-7.png" alt="Printed notation, page 471" width="257" height="80" style="width:3.084em;height:auto;vertical-align:-0.209em"> etc., or <img class="inline-scan" src="../scans/reflow-bands/p0496/b003-8.png" alt="Printed notation, page 471" width="160" height="83" style="width:1.920em;height:auto;vertical-align:-0.245em"> is identically <img class="inline-scan" src="../scans/reflow-bands/p0496/b003-9.png" alt="Printed notation, page 471" width="44" height="64" style="width:0.528em;height:auto;vertical-align:-0.053em"> as we asserted.

These considerations can be extended to the case where the <img class="inline-scan" src="../scans/reflow-inline/p0496/i011-1.png" alt="Original inline notation, page 471" width="67" height="61" style="width:0.804em;height:auto;vertical-align:-0.204em"> are not all distinct from each other and, perhaps, <img class="inline-scan" src="../../scans/p0496/i012.png" alt="Original inline notation, page 471" width="33" height="42" style="width:0.396em;height:auto;vertical-align:-0.012em"> of the values <img class="inline-scan" src="../../scans/p0496/i013.png" alt="Original inline notation, page 471" width="69" height="60" style="width:0.828em;height:auto;vertical-align:-0.228em"> agree; that is, <img class="inline-scan" src="../scans/reflow-bands/p0496/b004-0.png" alt="Printed notation, page 471" width="784" height="62" style="width:9.408em;height:auto;vertical-align:-0.209em"> In the interpolation problem we shall then require that <img class="inline-scan" src="../../scans/p0496/i014.png" alt="Original inline notation, page 471" width="141" height="84" style="width:1.692em;height:auto;vertical-align:-0.264em"> and the derivatives <img class="inline-scan" src="../scans/p0496/i015.png" alt="Original inline notation, page 471" width="672" height="84" style="width:8.064em;height:auto;vertical-align:-0.264em"> should assume preassigned values for <img class="inline-scan" src="../scans/reflow-inline/p0496/i018-2.png" alt="Original printed text, page 471" width="256" height="78" style="width:3.072em;height:auto;vertical-align:-0.192em"> and correspondingly for

[![Original typesetting, page 471](../scans/reflow-bands/p0496/b005-0.png)](../scans/reflow-bands/p0496/b005-0.png)

ness theorem, as well as the proofs, hold unchanged in this case.

### A.II.2 Construction of the Solution. Newton’s Interpolation Formula {#chapter-05-s14}

We shall now construct an interpolation polynomial <img class="inline-scan" src="../scans/reflow-inline/p0496/i020-1.png" alt="Original inline notation, page 471" width="142" height="83" style="width:1.704em;height:auto;vertical-align:-0.240em"> of <img class="inline-scan" src="../scans/reflow-inline/p0496/i020-3.png" alt="Original inline notation, page 471" width="114" height="83" style="width:1.368em;height:auto;vertical-align:-0.240em"> degree, such that <img class="inline-scan" src="../scans/reflow-inline/p0496/i022-2.png" alt="Original printed text, page 471" width="967" height="90" style="width:11.604em;height:auto;vertical-align:-0.228em"> In order to construct it <img class="inline-scan" src="../scans/reflow-inline/p0496/i024-2.png" alt="Original printed text, page 471" width="68" height="62" style="width:0.816em;height:auto;vertical-align:0.036em"> a stepwise manner, we shall begin with the constant <img class="inline-scan" src="../../scans/p0496/i025.png" alt="Original inline notation, page 471" width="70" height="78" style="width:0.840em;height:auto;vertical-align:-0.204em"> which is a polynomial <img class="inline-scan" src="../scans/reflow-inline/p0496/i026-2.png" alt="Original inline notation, page 471" width="169" height="89" style="width:2.028em;height:auto;vertical-align:-0.252em"> of <img class="inline-scan" src="../scans/reflow-inline/p0496/i026-4.png" alt="Original inline notation, page 471" width="112" height="89" style="width:1.344em;height:auto;vertical-align:-0.252em"> order which for all <img class="inline-scan" src="../../scans/p0496/i027.png" alt="Original inline notation, page 471" width="43" height="38" style="width:0.516em;height:auto;vertical-align:0.036em"> and, in particular, for <img class="inline-scan" src="../../scans/p0496/i028.png" alt="Original inline notation, page 471" width="242" height="58" style="width:2.904em;height:auto;vertical-align:-0.144em"> assumes the value <img class="inline-scan" src="../../scans/p0496/i029.png" alt="Original inline notation, page 471" width="286" height="78" style="width:3.432em;height:auto;vertical-align:-0.168em"> To it we add a polynomial of first

[![Original typesetting on page 471, passage 6](../../scans/p0496/b006.png)](../../scans/p0496/b006.png)

then we determine <img class="inline-scan" src="../../scans/p0496/i030.png" alt="Original inline notation, page 471" width="83" height="77" style="width:0.996em;height:auto;vertical-align:-0.168em"> such that the sum has for <img class="inline-scan" src="../../scans/p0496/i031.png" alt="Original inline notation, page 471" width="257" height="58" style="width:3.084em;height:auto;vertical-align:-0.180em"> the correct value <img class="inline-scan" src="../scans/reflow-inline/p0496/i032-2.png" alt="Original inline notation, page 471" width="90" height="78" style="width:1.080em;height:auto;vertical-align:-0.156em"> The resulting polynomial of first degree we name <img class="inline-scan" src="../../scans/p0496/i033.png" alt="Original inline notation, page 471" width="190" height="85" style="width:2.280em;height:auto;vertical-align:-0.216em"> Now we add to <img class="inline-scan" src="../../scans/p0496/i034.png" alt="Original inline notation, page 471" width="170" height="83" style="width:2.040em;height:auto;vertical-align:-0.192em"> a polynomial of second order which vanishes for

[![Original typesetting on page 471, passage 7](../../scans/p0496/b007.png)](../../scans/p0496/b007.png)

<a id="page-497"></a>

## Page 472

[Original page](../../scans/p0497.png)

addition thus will <img class="inline-scan" src="../scans/reflow-inline/p0497/i002-2.png" alt="Original printed text, page 472" width="135" height="84" style="width:1.653em;height:auto;vertical-align:-0.257em"> change the. behavior at these two points; the factor <img class="inline-scan" src="../scans/reflow-inline/p0497/i006-2.png" alt="Original inline notation, page 472" width="85" height="82" style="width:1.041em;height:auto;vertical-align:-0.257em"> is then determined so that the resulting polynomial of second order, <img class="inline-scan" src="../scans/reflow-inline/p0497/i007-2.png" alt="Original printed text, page 472" width="190" height="84" style="width:2.327em;height:auto;vertical-align:-0.208em"> will also take the assigned value, in this <img class="inline-scan" src="../scans/reflow-inline/p0497/i010-2.png" alt="Original printed text, page 472" width="245" height="79" style="width:3.000em;height:auto;vertical-align:-0.208em"> at <img class="inline-scan" src="../scans/reflow-inline/p0497/i010-4.png" alt="Original printed text, page 472" width="253" height="79" style="width:3.098em;height:auto;vertical-align:-0.208em">

[![Original typesetting on page 472, passage 1](../../scans/p0497/b001.png)](../../scans/p0497/b001.png)

This procedure is continued until <img class="inline-scan" src="../../scans/p0497/i011.png" alt="Original inline notation, page 472" width="84" height="63" style="width:1.029em;height:auto;vertical-align:-0.037em"> points are reached and we obtain the polynomial

[![Original typesetting on page 472, passage 2](../../scans/p0497/b002.png)](../../scans/p0497/b002.png)

Our method of obtaining the coefficients <img class="inline-scan" src="../../scans/p0497/i012.png" alt="Original inline notation, page 472" width="84" height="77" style="width:1.029em;height:auto;vertical-align:-0.220em"> in the expression for <img class="inline-scan" src="../scans/reflow-inline/p0497/i013-1.png" alt="Original inline notation, page 472" width="46" height="84" style="width:0.563em;height:auto;vertical-align:-0.245em"> is made clear by substituting <img class="inline-scan" src="../scans/reflow-bands/p0497/b003-0.png" alt="Printed notation, page 472" width="1006" height="62" style="width:12.318em;height:auto;vertical-align:-0.224em"> in order, thus obtaining the system of <img class="inline-scan" src="../scans/reflow-bands/p0497/b003-1.png" alt="Printed notation, page 472" width="200" height="71" style="width:2.449em;height:auto;vertical-align:-0.115em"> equations

[![Original typesetting, page 472](../scans/reflow-bands/p0497/b003-2.png)](../scans/reflow-bands/p0497/b003-2.png)

Clearly, we can determine the coefficients <img class="inline-scan" src="../scans/reflow-bands/p0497/b003-3.png" alt="Printed notation, page 472" width="545" height="80" style="width:6.673em;height:auto;vertical-align:-0.213em"> successively so as to satisfy these equations, and in this way the interpolation

[![Original typesetting, page 472](../scans/reflow-bands/p0497/b004-0.png)](../scans/reflow-bands/p0497/b004-0.png)

When the values <img class="inline-scan" src="../scans/reflow-bands/p0497/b004-1.png" alt="Printed notation, page 472" width="67" height="61" style="width:0.820em;height:auto;vertical-align:-0.262em"> are <em>equidistant,</em> <img class="inline-scan" src="../scans/reflow-bands/p0497/b004-2.png" alt="Printed notation, page 472" width="493" height="78" style="width:6.037em;height:auto;vertical-align:-0.250em"> the result can be written explicitly in a more elegant manner. The equations for the <img class="inline-scan" src="../../scans/p0497/i014.png" alt="Original inline notation, page 472" width="77" height="70" style="width:0.943em;height:auto;vertical-align:-0.184em"> now become

[![Original typesetting on page 472, passage 5](../../scans/p0497/b005.png)](../../scans/p0497/b005.png)

The solutions may easily be expressed as *successive differences* of <img class="inline-scan" src="../../scans/p0497/i015.png" alt="Original inline notation, page 472" width="65" height="80" style="width:0.796em;height:auto;vertical-align:-0.220em"> Given any sequence (finite or infinite) of terms <img class="inline-scan" src="../scans/p0497/i016.png" alt="Original inline notation, page 472" width="437" height="82" style="width:5.351em;height:auto;vertical-align:-0.269em"> we call the expressions

[![Original typesetting on page 472, passage 6](../../scans/p0497/b006.png)](../../scans/p0497/b006.png)

the *first differences* of the <img class="inline-scan" src="../../scans/p0497/i017.png" alt="Original inline notation, page 472" width="89" height="80" style="width:1.090em;height:auto;vertical-align:-0.269em"> Applying the differencing process again to the sequence of <img class="inline-scan" src="../scans/p0497/i018.png" alt="Original inline notation, page 472" width="124" height="81" style="width:1.518em;height:auto;vertical-align:-0.282em"> we obtain the expressions

[![Original typesetting on page 472, passage 7](../../scans/p0497/b007.png)](../../scans/p0497/b007.png)

<a id="page-498"></a>

## Page 473

[Original page](../../scans/p0498.png)

[![Original typesetting on page 473, passage 1](../../scans/p0498/b001.png)](../../scans/p0498/b001.png)

which are the *second differences* of the <img class="inline-scan" src="../scans/reflow-inline/p0498/i001-1.png" alt="Original inline notation, page 473" width="89" height="81" style="width:1.136em;height:auto;vertical-align:-0.306em"> The <img class="inline-scan" src="../scans/reflow-inline/p0498/i001-3.png" alt="Original inline notation, page 473" width="105" height="81" style="width:1.340em;height:auto;vertical-align:-0.306em"> difference <img class="inline-scan" src="../scans/reflow-inline/p0498/i001-5.png" alt="Original inline notation, page 473" width="137" height="81" style="width:1.749em;height:auto;vertical-align:-0.306em"> is defined

[![Original typesetting on page 473, passage 2](../../scans/p0498/b002.png)](../../scans/p0498/b002.png)

it is given by the formula

[![Original typesetting on page 473, passage 3](../../scans/p0498/b003.png)](../../scans/p0498/b003.png)

which follows by a simple inductive argument left to the reader. With this terminology the coefficients <img class="inline-scan" src="../../scans/p0498/i002.png" alt="Original inline notation, page 473" width="79" height="73" style="width:1.009em;height:auto;vertical-align:-0.243em"> can be written in the form

[![Original typesetting on page 473, passage 4](../../scans/p0498/b004.png)](../../scans/p0498/b004.png)

as can be verified by induction. <img class="inline-scan" src="../../scans/p0498/i003.png" alt="Original inline notation, page 473" width="22" height="37" style="width:0.281em;height:auto;vertical-align:0.294em">

[![Original typesetting on page 473, passage 5](../../scans/p0498/b005.png)](../../scans/p0498/b005.png)

from <img class="inline-scan" src="../scans/reflow-inline/p0498/i004-2.png" alt="Original printed text, page 473" width="314" height="71" style="width:4.282em;height:auto;vertical-align:-0.232em"> <i>Newton's</i> <i>interpolation</i> <img class="inline-scan" src="../scans/reflow-inline/p0498/i005-2.png" alt="Original printed text, page 473" width="315" height="85" style="width:4.295em;height:auto;vertical-align:-0.341em">

[![Original typesetting on page 473, passage 6](../../scans/p0498/b006.png)](../../scans/p0498/b006.png)

If <img class="inline-scan" src="../scans/reflow-inline/p0498/i006-2.png" alt="Original inline notation, page 473" width="392" height="81" style="width:5.004em;height:auto;vertical-align:-0.306em"> are the values of a function <img class="inline-scan" src="../../scans/p0498/i007.png" alt="Original inline notation, page 473" width="139" height="80" style="width:1.774em;height:auto;vertical-align:-0.268em"> at the points <img class="inline-scan" src="../scans/p0498/i008.png" alt="Original inline notation, page 473" width="457" height="68" style="width:5.834em;height:auto;vertical-align:-0.332em"> <img class="inline-scan" src="../../scans/p0498/i009.png" alt="Original inline notation, page 473" width="380" height="79" style="width:4.851em;height:auto;vertical-align:-0.319em"> continuous derivatives through the <img class="inline-scan" src="../../scans/p0498/i010.png" alt="Original inline notation, page 473" width="106" height="56" style="width:1.353em;height:auto;vertical-align:0.013em"> order, then <img class="inline-scan" src="../scans/reflow-inline/p0498/i011-1.png" alt="Original inline notation, page 473" width="216" height="82" style="width:2.758em;height:auto;vertical-align:-0.268em"> is <img class="inline-scan" src="../scans/reflow-inline/p0498/i011-3.png" alt="Original inline notation, page 473" width="78" height="82" style="width:0.996em;height:auto;vertical-align:-0.268em">

[![Original typesetting on page 473, passage 7](../../scans/p0498/b007.png)](../../scans/p0498/b007.png)

<img class="inline-scan" src="../../scans/p0498/i012.png" alt="Original inline notation, page 473" width="21" height="29" style="width:0.286em;height:auto;vertical-align:0.232em"> We have to verify that the values <img class="inline-scan" src="../../scans/p0498/i013.png" alt="Original inline notation, page 473" width="76" height="69" style="width:1.036em;height:auto;vertical-align:-0.245em"> given by <img class="inline-scan" src="../../scans/p0498/i014.png" alt="Original inline notation, page 473" width="112" height="63" style="width:1.527em;height:auto;vertical-align:-0.150em"> satisfy the equations <img class="inline-scan" src="../../scans/p0498/i015.png" alt="Original inline notation, page 473" width="138" height="64" style="width:1.882em;height:auto;vertical-align:-0.136em"> that is, for any sequence <img class="inline-scan" src="../scans/reflow-bands/p0498/b008-0.png" alt="Printed notation, page 473" width="406" height="76" style="width:5.536em;height:auto;vertical-align:-0.292em"> the identity

[![Original typesetting, page 473](../scans/reflow-bands/p0498/b008-1.png)](../scans/reflow-bands/p0498/b008-1.png)

is satisfied. Assuming that this is true for a certain <img class="inline-scan" src="../scans/reflow-bands/p0498/b008-2.png" alt="Printed notation, page 473" width="59" height="64" style="width:0.805em;height:auto;vertical-align:-0.169em"> we must show that

[![Original typesetting, page 473](../scans/reflow-bands/p0498/b008-3.png)](../scans/reflow-bands/p0498/b008-3.png)

which is the identity for the case <img class="inline-scan" src="../scans/reflow-bands/p0498/b008-4.png" alt="Printed notation, page 473" width="198" height="60" style="width:2.700em;height:auto;vertical-align:-0.101em">

[![Original typesetting, page 473](../scans/reflow-bands/p0498/b008-5.png)](../scans/reflow-bands/p0498/b008-5.png)

<a id="page-499"></a>

## Page 474

[Original page](../../scans/p0499.png)

approximation to the derivative <img class="inline-scan" src="../scans/reflow-bands/p0499/b001-0.png" alt="Printed notation, page 474" width="268" height="88" style="width:3.153em;height:auto;vertical-align:-0.275em"> we shall show on <img class="inline-scan" src="../scans/reflow-bands/p0499/b001-1.png" alt="Printed notation, page 474" width="200" height="80" style="width:2.353em;height:auto;vertical-align:-0.299em"> that

[![Original typesetting, page 474](../scans/reflow-bands/p0499/b001-2.png)](../scans/reflow-bands/p0499/b001-2.png)

Since also

[![Original typesetting, page 474](../scans/reflow-bands/p0499/b002-0.png)](../scans/reflow-bands/p0499/b002-0.png)

we see that in this <img class="inline-scan" src="../scans/reflow-bands/p0499/b002-1.png" alt="Printed notation, page 474" width="280" height="72" style="width:3.294em;height:auto;vertical-align:-0.169em"> tends to the Taylor <img class="inline-scan" src="../scans/reflow-bands/p0499/b002-2.png" alt="Printed notation, page 474" width="554" height="82" style="width:6.518em;height:auto;vertical-align:-0.310em"> when <img class="inline-scan" src="../scans/reflow-bands/p0499/b002-3.png" alt="Printed notation, page 474" width="39" height="59" style="width:0.459em;height:auto;vertical-align:-0.039em"> tends

to zero.

We note that the construction of the interpolation polynomial is possible in the same manner, if, perhaps, the first <i>r</i> values <img class="inline-scan" src="../scans/reflow-inline/p0499/i004-4.png" alt="Original printed text, page 474" width="428" height="80" style="width:5.035em;height:auto;vertical-align:-0.235em"> coincide, and corresponding values <img class="inline-scan" src="../scans/p0499/i005.png" alt="Original inline notation, page 474" width="594" height="91" style="width:6.988em;height:auto;vertical-align:-0.282em"> are preassigned for <img class="inline-scan" src="../scans/reflow-bands/p0499/b003-0.png" alt="Printed notation, page 474" width="974" height="87" style="width:11.459em;height:auto;vertical-align:-0.275em"> which coincide with the values

[![Original typesetting, page 474](../scans/reflow-bands/p0499/b003-1.png)](../scans/reflow-bands/p0499/b003-1.png)

for a given <img class="inline-scan" src="../scans/reflow-bands/p0499/b003-2.png" alt="Printed notation, page 474" width="729" height="86" style="width:8.576em;height:auto;vertical-align:-0.264em"> we write the form

[![Original typesetting, page 474](../scans/reflow-bands/p0499/b003-3.png)](../scans/reflow-bands/p0499/b003-3.png)

we then determine the <img class="inline-scan" src="../scans/reflow-bands/p0499/b003-4.png" alt="Printed notation, page 474" width="86" height="77" style="width:1.012em;height:auto;vertical-align:-0.216em"> in order from the equations

[![Original typesetting, page 474](../scans/reflow-bands/p0499/b003-5.png)](../scans/reflow-bands/p0499/b003-5.png)

### A.II.3 The Estimate of the Remainder {#chapter-05-s15}

For the foregoing considerations it did not matter how the values <img class="inline-scan" src="../scans/p0499/i006.png" alt="Original inline notation, page 474" width="457" height="79" style="width:5.376em;height:auto;vertical-align:-0.188em"> were originally given. For instance, if these values were obtained from physical observations, the problem of constructing the interpolation polynomial could still be completely solved, giving us then in <img class="inline-scan" src="../../scans/p0499/i007.png" alt="Original inline notation, page 474" width="142" height="83" style="width:1.671em;height:auto;vertical-align:-0.212em"> a simple smooth function defined for all <img class="inline-scan" src="../../scans/p0499/i008.png" alt="Original inline notation, page 474" width="42" height="39" style="width:0.494em;height:auto;vertical-align:0.024em"> and taking the observed values at the given points, which can be used to "predict" approximate values for <img class="inline-scan" src="../../scans/p0499/i009.png" alt="Original inline notation, page 474" width="152" height="85" style="width:1.788em;height:auto;vertical-align:-0.259em"> at other <img class="inline-scan" src="../../scans/p0499/i010.png" alt="Original inline notation, page 474" width="59" height="42" style="width:0.694em;height:auto;vertical-align:0.000em"> However, if the <img class="inline-scan" src="../../scans/p0499/i011.png" alt="Original inline notation, page 474" width="460" height="85" style="width:5.412em;height:auto;vertical-align:-0.247em"> taking the <img class="inline-scan" src="../scans/reflow-bands/p0499/b004-0.png" alt="Printed notation, page 474" width="201" height="70" style="width:2.365em;height:auto;vertical-align:-0.099em"> given values <img class="inline-scan" src="../scans/reflow-bands/p0499/b004-1.png" alt="Printed notation, page 474" width="79" height="86" style="width:0.929em;height:auto;vertical-align:-0.264em"> at the given points <img class="inline-scan" src="../scans/reflow-bands/p0499/b004-2.png" alt="Printed notation, page 474" width="77" height="61" style="width:0.906em;height:auto;vertical-align:-0.205em"> is defined also for intermediate values <img class="inline-scan" src="../../scans/p0499/i012.png" alt="Original inline notation, page 474" width="60" height="53" style="width:0.706em;height:auto;vertical-align:-0.153em"> we have to face the new problem of estimating

[![Original typesetting, page 474](../scans/reflow-bands/p0499/b005-0.png)](../scans/reflow-bands/p0499/b005-0.png)

know at first only that <img class="inline-scan" src="../scans/reflow-bands/p0499/b005-1.png" alt="Printed notation, page 474" width="1128" height="84" style="width:13.271em;height:auto;vertical-align:-0.227em"> In order to be able to say more, we must make further assumptions on the behavior

<a id="page-500"></a>

## Page 475

[Original page](../../scans/p0500.png)

of the <img class="inline-scan" src="../../scans/p0500/i001.png" alt="Original inline notation, page 475" width="472" height="86" style="width:5.780em;height:auto;vertical-align:-0.294em"> which affect the remainder <img class="inline-scan" src="../../scans/p0500/i002.png" alt="Original inline notation, page 475" width="171" height="79" style="width:2.094em;height:auto;vertical-align:-0.220em"> We will therefore assume that in the interval under consideration <img class="inline-scan" src="../../scans/p0500/i003.png" alt="Original inline notation, page 475" width="151" height="85" style="width:1.849em;height:auto;vertical-align:-0.294em"> has continuous derivatives of at least the <img class="inline-scan" src="../scans/reflow-bands/p0500/b001-0.png" alt="Printed notation, page 475" width="336" height="86" style="width:4.092em;height:auto;vertical-align:-0.248em"> order.

We note at first that for every choice of the constant <img class="inline-scan" src="../scans/reflow-bands/p0500/b001-1.png" alt="Printed notation, page 475" width="55" height="55" style="width:0.673em;height:auto;vertical-align:-0.176em"> the function

[![Original typesetting, page 475](../scans/reflow-bands/p0500/b001-2.png)](../scans/reflow-bands/p0500/b001-2.png)

vanishes at the <img class="inline-scan" src="../scans/reflow-inline/p0500/i004-1.png" alt="Original inline notation, page 475" width="199" height="84" style="width:2.437em;height:auto;vertical-align:-0.282em"> points <img class="inline-scan" src="../scans/reflow-inline/p0500/i004-3.png" alt="Original inline notation, page 475" width="389" height="84" style="width:4.763em;height:auto;vertical-align:-0.282em"> Choose now any value <img class="inline-scan" src="../../scans/p0500/i005.png" alt="Original inline notation, page 475" width="42" height="57" style="width:0.514em;height:auto;vertical-align:-0.196em"> distinct from <img class="inline-scan" src="../scans/reflow-bands/p0500/b002-0.png" alt="Printed notation, page 475" width="502" height="61" style="width:6.147em;height:auto;vertical-align:-0.238em"> We can then determine <img class="inline-scan" src="../scans/reflow-bands/p0500/b002-1.png" alt="Printed notation, page 475" width="36" height="43" style="width:0.441em;height:auto;vertical-align:-0.017em"> so that <img class="inline-scan" src="../scans/reflow-bands/p0500/b002-2.png" alt="Printed notation, page 475" width="341" height="81" style="width:4.176em;height:auto;vertical-align:-0.225em">

that is,

[![Original typesetting on page 475, passage 3](../../scans/p0500/b003.png)](../../scans/p0500/b003.png)

Then there are <img class="inline-scan" src="../../scans/p0500/i006.png" alt="Original inline notation, page 475" width="206" height="70" style="width:2.522em;height:auto;vertical-align:-0.110em"> points at which <img class="inline-scan" src="../../scans/p0500/i007.png" alt="Original inline notation, page 475" width="153" height="78" style="width:1.873em;height:auto;vertical-align:-0.184em"> vanishes. We apply the generalized Rolle's theorem used earlier to <img class="inline-scan" src="../../scans/p0500/i008.png" alt="Original inline notation, page 475" width="183" height="78" style="width:2.241em;height:auto;vertical-align:-0.208em"> by this we know there is a value <img class="inline-scan" src="../../scans/p0500/i009.png" alt="Original inline notation, page 475" width="214" height="71" style="width:2.620em;height:auto;vertical-align:-0.110em"> between the largest and the smallest of the values

[![Original typesetting on page 475, passage 4](../../scans/p0500/b004.png)](../../scans/p0500/b004.png)

and <img class="inline-scan" src="../scans/reflow-inline/p0500/i010-2.png" alt="Original inline notation, page 475" width="271" height="84" style="width:3.319em;height:auto;vertical-align:-0.257em"> polynomial of <img class="inline-scan" src="../../scans/p0500/i011.png" alt="Original inline notation, page 475" width="113" height="62" style="width:1.384em;height:auto;vertical-align:-0.012em"> order, has an identically vanishing <img class="inline-scan" src="../scans/reflow-bands/p0500/b005-0.png" alt="Printed notation, page 475" width="336" height="81" style="width:4.114em;height:auto;vertical-align:-0.213em"> derivative, we have

[![Original typesetting, page 475](../scans/reflow-bands/p0500/b005-1.png)](../scans/reflow-bands/p0500/b005-1.png)

Thus we have obtained for <img class="inline-scan" src="../scans/reflow-bands/p0500/b005-2.png" alt="Printed notation, page 475" width="56" height="55" style="width:0.686em;height:auto;vertical-align:-0.189em"> a second expression <img class="inline-scan" src="../scans/reflow-bands/p0500/b005-3.png" alt="Printed notation, page 475" width="791" height="85" style="width:9.686em;height:auto;vertical-align:-0.262em"> containing <img class="inline-scan" src="../scans/reflow-inline/p0500/i012-2.png" alt="Original inline notation, page 475" width="37" height="84" style="width:0.453em;height:auto;vertical-align:-0.282em"> and depending in some manner on <img class="inline-scan" src="../../scans/p0500/i013.png" alt="Original inline notation, page 475" width="60" height="57" style="width:0.735em;height:auto;vertical-align:-0.171em"> We now use the equation <img class="inline-scan" src="../scans/reflow-inline/p0500/i014-2.png" alt="Original printed text, page 475" width="341" height="86" style="width:4.175em;height:auto;vertical-align:-0.294em"> in which <i>y</i> is completely arbitrary and therefore can be replaced by <img class="inline-scan" src="../scans/reflow-bands/p0500/b006-0.png" alt="Printed notation, page 475" width="62" height="55" style="width:0.757em;height:auto;vertical-align:-0.164em"> and obtain the representation

[![Original typesetting, page 475](../scans/reflow-bands/p0500/b006-1.png)](../scans/reflow-bands/p0500/b006-1.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0500/b006-2.png" alt="Printed notation, page 475" width="39" height="73" style="width:0.478em;height:auto;vertical-align:-0.140em"> is some value lying between the smallest and the largest of the

[![Original typesetting, page 475](../scans/reflow-bands/p0500/b006-3.png)](../scans/reflow-bands/p0500/b006-3.png)

Thus the general problem of interpolation for a given function <img class="inline-scan" src="../../scans/p0500/i017.png" alt="Original inline notation, page 475" width="149" height="79" style="width:1.824em;height:auto;vertical-align:-0.208em"> is completely solved. We have for <img class="inline-scan" src="../scans/reflow-bands/p0500/b007-0.png" alt="Printed notation, page 475" width="151" height="80" style="width:1.849em;height:auto;vertical-align:-0.224em"> the representation

[![Original typesetting, page 475](../scans/reflow-bands/p0500/b007-1.png)](../scans/reflow-bands/p0500/b007-1.png)

where the coefficients <img class="inline-scan" src="../scans/reflow-bands/p0500/b007-2.png" alt="Printed notation, page 475" width="536" height="80" style="width:6.563em;height:auto;vertical-align:-0.213em"> can be found successively from the values of <i>f</i> at the points <img class="inline-scan" src="../scans/reflow-inline/p0500/i019-2.png" alt="Original printed text, page 475" width="482" height="85" style="width:5.902em;height:auto;vertical-align:-0.269em"> by the recursion formulas

<img class="inline-scan" src="../scans/reflow-bands/p0500/b008-0.png" alt="Printed notation, page 475" width="499" height="86" style="width:6.110em;height:auto;vertical-align:-0.287em"> and where the remainder <img class="inline-scan" src="../scans/reflow-bands/p0500/b008-1.png" alt="Printed notation, page 475" width="95" height="78" style="width:1.163em;height:auto;vertical-align:-0.213em"> is of the form

[![Original typesetting, page 475](../scans/reflow-bands/p0500/b008-2.png)](../scans/reflow-bands/p0500/b008-2.png)

with a suitable number <img class="inline-scan" src="../../scans/p0500/i021.png" alt="Original inline notation, page 475" width="36" height="71" style="width:0.441em;height:auto;vertical-align:-0.110em"> between the largest and smallest of the values

[![Original typesetting on page 475, passage 9](../../scans/p0500/b009.png)](../../scans/p0500/b009.png)

<a id="page-501"></a>

## Page 476

[Original page](../../scans/p0501.png)

If we take the corresponding formula <img class="inline-scan" src="../scans/reflow-bands/p0501/b001-0.png" alt="Printed notation, page 476" width="443" height="81" style="width:5.212em;height:auto;vertical-align:-0.228em"> with <img class="inline-scan" src="../scans/reflow-bands/p0501/b001-1.png" alt="Printed notation, page 476" width="41" height="44" style="width:0.482em;height:auto;vertical-align:-0.052em"> replaced

[![Original typesetting, page 476](../scans/reflow-bands/p0501/b001-2.png)](../scans/reflow-bands/p0501/b001-2.png)

For <img class="inline-scan" src="../scans/reflow-inline/p0501/i001-2.png" alt="Original printed text, page 476" width="242" height="77" style="width:2.847em;height:auto;vertical-align:-0.188em"> we have <img class="inline-scan" src="../scans/reflow-inline/p0501/i002-2.png" alt="Original printed text, page 476" width="279" height="79" style="width:3.282em;height:auto;vertical-align:-0.200em"> and hence for the coefficient <img class="inline-scan" src="../scans/reflow-inline/p0501/i004-2.png" alt="Original printed text, page 476" width="91" height="80" style="width:1.071em;height:auto;vertical-align:-0.224em"> (using (40)

[![Original typesetting on page 476, passage 2](../../scans/p0501/b002.png)](../../scans/p0501/b002.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0501/i006-2.png" alt="Original inline notation, page 476" width="38" height="72" style="width:0.447em;height:auto;vertical-align:-0.106em"> lies between the smallest and largest of the values <img class="inline-scan" src="../scans/p0501/i007.png" alt="Original inline notation, page 476" width="509" height="59" style="width:5.988em;height:auto;vertical-align:-0.200em"> Similar representations exist for <img class="inline-scan" src="../scans/p0501/i008.png" alt="Original inline notation, page 476" width="695" height="77" style="width:8.176em;height:auto;vertical-align:-0.188em"> Thus we recognize that if the points <img class="inline-scan" src="../../scans/p0501/i009.png" alt="Original inline notation, page 476" width="494" height="59" style="width:5.812em;height:auto;vertical-align:-0.200em"> are tending together to one and the same point, perhaps the origin, then our interpolation formula <img class="inline-scan" src="../../scans/p0501/i010.png" alt="Original inline notation, page 476" width="132" height="79" style="width:1.553em;height:auto;vertical-align:-0.200em"> goes term for term into the Taylor formula <img class="inline-scan" src="../../scans/p0501/i011.png" alt="Original inline notation, page 476" width="486" height="84" style="width:5.718em;height:auto;vertical-align:-0.282em"> with the Lagrange form <img class="inline-scan" src="../../scans/p0501/i012.png" alt="Original inline notation, page 476" width="408" height="85" style="width:4.800em;height:auto;vertical-align:-0.271em"> of the remainder. The Taylor formula can thus be considered a limiting case of the Newton interpolation formula.

This formula enables us to give precise meaning to an expression commonly used in geometry. The osculating parabola which meets a given curve at a point, of <img class="inline-scan" src="../scans/reflow-bands/p0501/b003-0.png" alt="Printed notation, page 476" width="115" height="62" style="width:1.353em;height:auto;vertical-align:-0.004em"> order, is said to have <img class="inline-scan" src="../scans/reflow-bands/p0501/b003-1.png" alt="Printed notation, page 476" width="303" height="81" style="width:3.565em;height:auto;vertical-align:-0.204em"> consecutive points in common" with the given curve at the point. Actually, we obtain this osculating parabola if we find a parabola having <img class="inline-scan" src="../scans/reflow-bands/p0501/b003-2.png" alt="Printed notation, page 476" width="201" height="71" style="width:2.365em;height:auto;vertical-align:-0.134em"> points in common with the curve, and then draw these points together. Analytically, this just corresponds to the transition from the interpolating to the Taylor polynomial. In the same fashion we can characterize the osculation of arbitrary curves. For example, the circle of curvature is that circle which has three consecutive points in common with the given curve.

The interpolation formula can be expected to give the values of a function whose values at some definite points are known, with a high degree of accuracy *between* these points (both <img class="inline-scan" src="../../scans/p0501/i013.png" alt="Original inline notation, page 476" width="326" height="87" style="width:3.835em;height:auto;vertical-align:-0.259em"> and the <img class="inline-scan" src="../scans/reflow-inline/p0501/i014-1.png" alt="Original printed text, page 476" width="267" height="78" style="width:3.141em;height:auto;vertical-align:-0.224em"> are then bounded). If the value <i>x</i> lies outside the intervals of the points <img class="inline-scan" src="../scans/p0501/i018.png" alt="Original inline notation, page 476" width="498" height="57" style="width:5.859em;height:auto;vertical-align:-0.200em"> we speak of *extrapolation.* By means of such an extrapolation we shall obtain good agreement provided the point <img class="inline-scan" src="../../scans/p0501/i019.png" alt="Original inline notation, page 476" width="41" height="38" style="width:0.482em;height:auto;vertical-align:0.047em"> is sufficiently near the given points. The Taylor formula corresponds in a sense to *complete extrapolation;* in general, it is suitable for use only in a neighborhood of a point.

### A.II.4 The Lagrange Interpolation Formula {#chapter-05-s16}

[![Original typesetting on page 476, passage 4](../../scans/p0501/b004.png)](../../scans/p0501/b004.png)

In closing, we solve the interpolation problem by a somewhat different formula, due to Lagrange, and differing from Newton's interpolation formula insofar as each individual term contains only one of

<a id="page-502"></a>

## Page 477

[Original page](../../scans/p0502.png)

the given values of the function. Moreover, the formula gives <img class="inline-scan" src="../scans/reflow-bands/p0502/b001-0.png" alt="Printed notation, page 477" width="143" height="86" style="width:1.682em;height:auto;vertical-align:-0.251em"> quite

[![Original typesetting, page 477](../scans/reflow-bands/p0502/b001-1.png)](../scans/reflow-bands/p0502/b001-1.png)

brevity we introduce the polynomial of <img class="inline-scan" src="../scans/reflow-bands/p0502/b001-2.png" alt="Printed notation, page 477" width="336" height="81" style="width:3.953em;height:auto;vertical-align:-0.216em"> degree

[![Original typesetting, page 477](../scans/reflow-bands/p0502/b001-3.png)](../scans/reflow-bands/p0502/b001-3.png)

corresponding to the given points <img class="inline-scan" src="../../scans/p0502/i001.png" alt="Original inline notation, page 477" width="87" height="58" style="width:1.024em;height:auto;vertical-align:-0.188em"> Differentiating by the product rule and substituting then successively for <img class="inline-scan" src="../../scans/p0502/i002.png" alt="Original inline notation, page 477" width="42" height="38" style="width:0.494em;height:auto;vertical-align:0.035em"> the values <img class="inline-scan" src="../scans/reflow-inline/p0502/i003-1.png" alt="Original inline notation, page 477" width="389" height="59" style="width:4.576em;height:auto;vertical-align:-0.212em"> we obtain the relations

[![Original typesetting on page 477, passage 2](../../scans/p0502/b002.png)](../../scans/p0502/b002.png)

We note that

[![Original typesetting on page 477, passage 3](../../scans/p0502/b003.png)](../../scans/p0502/b003.png)

is a polynomial of <img class="inline-scan" src="../scans/reflow-inline/p0502/i005-2.png" alt="Original printed text, page 477" width="114" height="84" style="width:1.341em;height:auto;vertical-align:-0.235em"> degree, having at the point <img class="inline-scan" src="../scans/reflow-inline/p0502/i007-2.png" alt="Original printed text, page 477" width="255" height="84" style="width:3.000em;height:auto;vertical-align:-0.259em"> the value 1, and at the remaining points <img class="inline-scan" src="../../scans/p0502/i009.png" alt="Original inline notation, page 477" width="88" height="60" style="width:1.035em;height:auto;vertical-align:-0.224em"> the value <img class="inline-scan" src="../../scans/p0502/i010.png" alt="Original inline notation, page 477" width="70" height="70" style="width:0.824em;height:auto;vertical-align:-0.165em"> then it is immediately clear that the expression

[![Original typesetting on page 477, passage 4](../../scans/p0502/b004.png)](../../scans/p0502/b004.png)

is the desired interpolation polynomial. This is the *interpolation*

*formula of Lagrange.*

### Problems {#chapter-05-s17}

[![Original typesetting on page 477, passage 6](../../scans/p0502/b006.png)](../../scans/p0502/b006.png)

<img class="inline-scan" src="../../scans/p0502/i011.png" alt="Original inline notation, page 477" width="54" height="56" style="width:0.635em;height:auto;vertical-align:0.000em"> Give the complete formal derivation of the remainder formula <img class="inline-scan" src="../../scans/p0502/i012.png" alt="Original inline notation, page 477" width="143" height="70" style="width:1.682em;height:auto;vertical-align:-0.176em"> <img class="inline-scan" src="../scans/p0502/i013.png" alt="Original inline notation, page 477" width="221" height="77" style="width:2.600em;height:auto;vertical-align:-0.247em"> using mathematical induction.

<img class="inline-scan" src="../../scans/p0502/i014.png" alt="Original inline notation, page 477" width="174" height="86" style="width:2.356em;height:auto;vertical-align:-0.190em"> *Variant of Proof of Taylor's Theorem)*

[![Original typesetting, page 477](../scans/reflow-bands/p0502/b007-0.png)](../scans/reflow-bands/p0502/b007-0.png)

interval.

<a id="page-503"></a>

## Page 478

[Original page](../../scans/p0503.png)

<img class="inline-scan" src="../scans/reflow-bands/p0503/b001-0.png" alt="Printed notation, page 478" width="377" height="81" style="width:4.917em;height:auto;vertical-align:-0.279em"> be a sufficiently differentiable function on <img class="inline-scan" src="../scans/reflow-bands/p0503/b001-1.png" alt="Printed notation, page 478" width="687" height="74" style="width:8.961em;height:auto;vertical-align:-0.240em"> be the Taylor polynomial for <img class="inline-scan" src="../scans/reflow-bands/p0503/b001-2.png" alt="Printed notation, page 478" width="472" height="83" style="width:6.157em;height:auto;vertical-align:-0.304em"> Apply the result of <img class="inline-scan" src="../scans/reflow-bands/p0503/b001-3.png" alt="Printed notation, page 478" width="89" height="75" style="width:1.161em;height:auto;vertical-align:-0.239em"> to the

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b001-4.png)](../scans/reflow-bands/p0503/b001-4.png)

rough estimate for the remainder.

3. Let <img class="inline-scan" src="../scans/reflow-inline/p0503/i001-3.png" alt="Original inline notation, page 478" width="140" height="81" style="width:1.826em;height:auto;vertical-align:-0.274em"> have a continuous derivative in the interval <img class="inline-scan" src="../scans/reflow-inline/p0503/i002-1.png" alt="Original inline notation, page 478" width="364" height="68" style="width:4.748em;height:auto;vertical-align:-0.183em"> and let <img class="inline-scan" src="../scans/reflow-bands/p0503/b002-0.png" alt="Printed notation, page 478" width="321" height="81" style="width:4.187em;height:auto;vertical-align:-0.304em"> for every value of <img class="inline-scan" src="../scans/reflow-bands/p0503/b002-1.png" alt="Printed notation, page 478" width="60" height="42" style="width:0.783em;height:auto;vertical-align:-0.030em"> Then if <img class="inline-scan" src="../scans/reflow-bands/p0503/b002-2.png" alt="Printed notation, page 478" width="33" height="62" style="width:0.430em;height:auto;vertical-align:-0.096em"> is any point in the interval, the

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b002-3.png)](../scans/reflow-bands/p0503/b002-3.png)

<img class="inline-scan" src="../scans/reflow-bands/p0503/b002-4.png" alt="Printed notation, page 478" width="60" height="57" style="width:0.783em;height:auto;vertical-align:-0.030em"> Deduce the integral formula for the remainder <img class="inline-scan" src="../scans/reflow-bands/p0503/b002-5.png" alt="Printed notation, page 478" width="87" height="69" style="width:1.135em;height:auto;vertical-align:-0.213em"> by applying integration by parts to

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b002-6.png)](../scans/reflow-bands/p0503/b002-6.png)

<img class="inline-scan" src="../../scans/p0503/i003.png" alt="Original inline notation, page 478" width="58" height="55" style="width:0.757em;height:auto;vertical-align:-0.026em"> Integrate by parts the formula

[![Original typesetting on page 478, passage 3](../../scans/p0503/b003.png)](../../scans/p0503/b003.png)

and so obtain

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b004-0.png)](../scans/reflow-bands/p0503/b004-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0503/b004-1.png" alt="Printed notation, page 478" width="93" height="59" style="width:1.213em;height:auto;vertical-align:-0.031em"> Suppose that in some way a series for the function <img class="inline-scan" src="../scans/reflow-bands/p0503/b004-2.png" alt="Printed notation, page 478" width="142" height="81" style="width:1.852em;height:auto;vertical-align:-0.331em"> has been obtained, namely

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b004-3.png)](../scans/reflow-bands/p0503/b004-3.png)

where <img class="inline-scan" src="../scans/reflow-bands/p0503/b004-4.png" alt="Printed notation, page 478" width="451" height="57" style="width:5.883em;height:auto;vertical-align:-0.240em"> are constants, <img class="inline-scan" src="../scans/reflow-bands/p0503/b004-5.png" alt="Printed notation, page 478" width="296" height="73" style="width:3.861em;height:auto;vertical-align:-0.201em"> times continuously differentiable,

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b004-6.png)](../scans/reflow-bands/p0503/b004-6.png)

<img class="inline-scan" src="../../scans/p0503/i004.png" alt="Original inline notation, page 478" width="53" height="55" style="width:0.691em;height:auto;vertical-align:-0.026em"> Find the first four <img class="inline-scan" src="../../scans/p0503/i005.png" alt="Original inline notation, page 478" width="122" height="40" style="width:1.591em;height:auto;vertical-align:-0.026em"> vanishing terms of the Taylor series for the

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b005-0.png)](../scans/reflow-bands/p0503/b005-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0503/b005-1.png" alt="Printed notation, page 478" width="57" height="57" style="width:0.743em;height:auto;vertical-align:-0.058em"> Find the Taylor series for <img class="inline-scan" src="../scans/reflow-bands/p0503/b005-2.png" alt="Printed notation, page 478" width="293" height="60" style="width:3.822em;height:auto;vertical-align:-0.044em"> in the neighborhood of <img class="inline-scan" src="../scans/reflow-bands/p0503/b005-3.png" alt="Printed notation, page 478" width="195" height="56" style="width:2.543em;height:auto;vertical-align:-0.018em"> by

[![Original typesetting, page 478](../scans/reflow-bands/p0503/b005-4.png)](../scans/reflow-bands/p0503/b005-4.png)

Compare Section <img class="inline-scan" src="../scans/reflow-inline/p0503/i006-2.png" alt="Original printed text, page 478" width="111" height="79" style="width:1.448em;height:auto;vertical-align:-0.300em"> Problem 2.

<img class="inline-scan" src="../../scans/p0503/i007.png" alt="Original inline notation, page 478" width="89" height="56" style="width:1.161em;height:auto;vertical-align:-0.026em"> Find the first three <img class="inline-scan" src="../../scans/p0503/i008.png" alt="Original inline notation, page 478" width="122" height="39" style="width:1.591em;height:auto;vertical-align:-0.013em"> vanishing terms of the Taylor series for <img class="inline-scan" src="../../scans/p0503/i009.png" alt="Original inline notation, page 478" width="176" height="63" style="width:2.296em;height:auto;vertical-align:-0.013em"> in the neighborhood of <img class="inline-scan" src="../scans/reflow-inline/p0503/i011-2.png" alt="Original printed text, page 478" width="192" height="79" style="width:2.504em;height:auto;vertical-align:-0.287em"> by multiplying the Taylor series for <img class="inline-scan" src="../scans/reflow-inline/p0503/i014-2.png" alt="Original printed text, page 478" width="150" height="78" style="width:1.957em;height:auto;vertical-align:-0.248em"> by itself. Justify this procedure.

<img class="inline-scan" src="../scans/reflow-bands/p0503/b006-0.png" alt="Printed notation, page 478" width="91" height="58" style="width:1.187em;height:auto;vertical-align:-0.030em"> Find the first three nonvanishing terms of the Taylor series for <img class="inline-scan" src="../scans/reflow-bands/p0503/b006-1.png" alt="Printed notation, page 478" width="165" height="52" style="width:2.152em;height:auto;vertical-align:-0.017em"> in the neighborhood of <img class="inline-scan" src="../scans/reflow-bands/p0503/b006-2.png" alt="Printed notation, page 478" width="195" height="56" style="width:2.543em;height:auto;vertical-align:-0.030em"> by using the relation <img class="inline-scan" src="../scans/reflow-bands/p0503/b006-3.png" alt="Printed notation, page 478" width="635" height="76" style="width:8.283em;height:auto;vertical-align:-0.200em"> and justify the procedure.

<a id="page-504"></a>

## Page 479

[Original page](../../scans/p0504.png)

<img class="inline-scan" src="../scans/reflow-bands/p0504/b001-0.png" alt="Printed notation, page 479" width="94" height="58" style="width:1.213em;height:auto;vertical-align:0.008em"> Find the first three nonvanishing terms of the Taylor series for <img class="inline-scan" src="../scans/reflow-bands/p0504/b001-1.png" alt="Printed notation, page 479" width="228" height="79" style="width:2.942em;height:auto;vertical-align:-0.070em"> in the neighborhood of <img class="inline-scan" src="../scans/reflow-bands/p0504/b001-2.png" alt="Printed notation, page 479" width="195" height="56" style="width:2.516em;height:auto;vertical-align:-0.017em"> by applying the binomial theorem to the Taylor series for <img class="inline-scan" src="../../scans/p0504/i001.png" alt="Original inline notation, page 479" width="181" height="51" style="width:2.335em;height:auto;vertical-align:-0.116em"> and justify the procedure.

<img class="inline-scan" src="../../scans/p0504/i002.png" alt="Original inline notation, page 479" width="91" height="57" style="width:1.174em;height:auto;vertical-align:0.000em"> Find the Taylor series for <img class="inline-scan" src="../../scans/p0504/i003.png" alt="Original inline notation, page 479" width="361" height="74" style="width:4.658em;height:auto;vertical-align:-0.181em"> Compare Section <img class="inline-scan" src="../scans/reflow-inline/p0504/i004-1.png" alt="Original inline notation, page 479" width="111" height="68" style="width:1.432em;height:auto;vertical-align:-0.181em"> Problem 2.

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b002-0.png)](../scans/reflow-bands/p0504/b002-0.png)

<img class="inline-scan" src="../scans/reflow-bands/p0504/b002-1.png" alt="Printed notation, page 479" width="58" height="57" style="width:0.748em;height:auto;vertical-align:-0.005em"> The elliptic function <img class="inline-scan" src="../scans/reflow-bands/p0504/b002-2.png" alt="Printed notation, page 479" width="121" height="73" style="width:1.561em;height:auto;vertical-align:-0.173em"> has been defined (Section <img class="inline-scan" src="../scans/reflow-bands/p0504/b002-3.png" alt="Printed notation, page 479" width="197" height="72" style="width:2.542em;height:auto;vertical-align:-0.186em"> as the inverse of the elliptic integral

[![Original typesetting on page 479, passage 3](../../scans/p0504/b003.png)](../../scans/p0504/b003.png)

Find the Taylor expansion of <img class="inline-scan" src="../../scans/p0504/i005.png" alt="Original inline notation, page 479" width="119" height="72" style="width:1.535em;height:auto;vertical-align:-0.168em"> to the term of degree <img class="inline-scan" src="../../scans/p0504/i006.png" alt="Original inline notation, page 479" width="52" height="56" style="width:0.671em;height:auto;vertical-align:-0.026em">

<img class="inline-scan" src="../../scans/p0504/i007.png" alt="Original inline notation, page 479" width="92" height="56" style="width:1.187em;height:auto;vertical-align:0.000em"> Evaluate the following limits:

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b004-0.png)](../scans/reflow-bands/p0504/b004-0.png)

powers of <img class="inline-scan" src="../scans/reflow-bands/p0504/b004-1.png" alt="Printed notation, page 479" width="113" height="74" style="width:1.431em;height:auto;vertical-align:-0.157em">

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b004-2.png)](../scans/reflow-bands/p0504/b004-2.png)

<img class="inline-scan" src="../scans/reflow-bands/p0504/b004-3.png" alt="Printed notation, page 479" width="47" height="59" style="width:0.606em;height:auto;vertical-align:-0.018em"> apart form an electric dipole with moment <img class="inline-scan" src="../scans/reflow-bands/p0504/b004-4.png" alt="Printed notation, page 479" width="279" height="59" style="width:3.600em;height:auto;vertical-align:-0.044em"> Show that the potential

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b004-5.png)](../scans/reflow-bands/p0504/b004-5.png)

<img class="inline-scan" src="../scans/reflow-bands/p0504/b004-6.png" alt="Printed notation, page 479" width="90" height="72" style="width:1.161em;height:auto;vertical-align:-0.173em"> At a point situated on the perpendicular bisector of the dipole is <img class="inline-scan" src="../scans/reflow-bands/p0504/b004-7.png" alt="Printed notation, page 479" width="57" height="59" style="width:0.735em;height:auto;vertical-align:-0.044em">

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b004-8.png)](../scans/reflow-bands/p0504/b004-8.png)

energies of the separate charges.)

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b004-9.png)](../scans/reflow-bands/p0504/b004-9.png)

<img class="inline-scan" src="../scans/reflow-bands/p0504/b004-10.png" alt="Printed notation, page 479" width="58" height="58" style="width:0.748em;height:auto;vertical-align:-0.004em"> Prove if <img class="inline-scan" src="../scans/reflow-bands/p0504/b004-11.png" alt="Printed notation, page 479" width="607" height="82" style="width:7.832em;height:auto;vertical-align:-0.301em"> has sufficiently many derivatives at <img class="inline-scan" src="../scans/reflow-bands/p0504/b004-12.png" alt="Printed notation, page 479" width="197" height="41" style="width:2.542em;height:auto;vertical-align:-0.017em">

[![Original typesetting, page 479](../scans/reflow-bands/p0504/b004-13.png)](../scans/reflow-bands/p0504/b004-13.png)

<a id="page-505"></a>

## Page 480

[Original page](../../scans/p0505.png)

2. The curve <img class="inline-scan" src="../scans/reflow-inline/p0505/i001-3.png" alt="Original printed text, page 480" width="280" height="80" style="width:3.613em;height:auto;vertical-align:-0.323em"> passes through the origin <img class="inline-scan" src="../scans/reflow-inline/p0505/i002-2.png" alt="Original printed text, page 480" width="55" height="81" style="width:0.710em;height:auto;vertical-align:-0.310em"> and touches the <img class="inline-scan" src="../scans/reflow-inline/p0505/i003-2.png" alt="Original printed text, page 480" width="192" height="59" style="width:2.477em;height:auto;vertical-align:-0.039em"> at <img class="inline-scan" src="../scans/reflow-bands/p0505/b001-0.png" alt="Printed notation, page 480" width="76" height="59" style="width:0.981em;height:auto;vertical-align:-0.043em"> Show that the radius of curvature of the curve at <img class="inline-scan" src="../scans/reflow-bands/p0505/b001-1.png" alt="Printed notation, page 480" width="57" height="58" style="width:0.735em;height:auto;vertical-align:-0.043em"> is given by

[![Original typesetting, page 480](../scans/reflow-bands/p0505/b001-2.png)](../scans/reflow-bands/p0505/b001-2.png)

<img class="inline-scan" src="../../scans/p0505/i004.png" alt="Original inline notation, page 480" width="191" height="58" style="width:2.465em;height:auto;vertical-align:-0.013em"> is a circle which touches a given curve at a point <img class="inline-scan" src="../../scans/p0505/i005.png" alt="Original inline notation, page 480" width="54" height="54" style="width:0.697em;height:auto;vertical-align:-0.013em"> and passes through a neighboring point <img class="inline-scan" src="../../scans/p0505/i006.png" alt="Original inline notation, page 480" width="53" height="66" style="width:0.684em;height:auto;vertical-align:-0.155em"> of the curve. Show that the limit of the circle <img class="inline-scan" src="../scans/reflow-inline/p0505/i007-1.png" alt="Original printed text, page 480" width="396" height="69" style="width:5.110em;height:auto;vertical-align:-0.181em"> is the circle of curvature of the curve at <i>P</i>.

<img class="inline-scan" src="../../scans/p0505/i011.png" alt="Original inline notation, page 480" width="91" height="58" style="width:1.174em;height:auto;vertical-align:-0.026em"> Show that the order of contact of a curve and its osculating circle is at least three at points where the radius of curvature is a maximum or minimum.

<img class="inline-scan" src="../../scans/p0505/i012.png" alt="Original inline notation, page 480" width="90" height="57" style="width:1.161em;height:auto;vertical-align:-0.013em"> Show that the osculating circle at a point where the radius of curvature is a maximum or minimum does not cross the curve unless the contact is of higher than third order.

<img class="inline-scan" src="../../scans/p0505/i013.png" alt="Original inline notation, page 480" width="90" height="57" style="width:1.161em;height:auto;vertical-align:-0.026em"> Find the maxima and minima of the following functions:

[![Original typesetting on page 480, passage 2](../../scans/p0505/b002.png)](../../scans/p0505/b002.png)

1. Prove <img class="inline-scan" src="../scans/reflow-inline/p0505/i014-3.png" alt="Original inline notation, page 480" width="167" height="80" style="width:2.155em;height:auto;vertical-align:-0.323em"> continuous on the interval <img class="inline-scan" src="../scans/reflow-inline/p0505/i015-1.png" alt="Original inline notation, page 480" width="160" height="68" style="width:2.064em;height:auto;vertical-align:-0.155em"> that

[![Original typesetting on page 480, passage 3](../../scans/p0505/b003.png)](../../scans/p0505/b003.png)

<img class="inline-scan" src="../../scans/p0505/i016.png" alt="Original inline notation, page 480" width="58" height="55" style="width:0.748em;height:auto;vertical-align:-0.039em"> Prove that the function <img class="inline-scan" src="../../scans/p0505/i017.png" alt="Original inline notation, page 480" width="611" height="75" style="width:7.884em;height:auto;vertical-align:-0.181em"> is continuous at <img class="inline-scan" src="../../scans/p0505/i018.png" alt="Original inline notation, page 480" width="211" height="57" style="width:2.723em;height:auto;vertical-align:0.000em">
