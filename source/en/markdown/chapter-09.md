# Chapter 9. Differential Equations for the Simplest Types of Vibration

<a id="page-658"></a>

## Page 633

[Original page](../../scans/p0658.png)

On several previous occasions we have met with *differential equations*, that is, equations from which an unknown function is to be determined and which involve not only this function itself but also its derivatives.

The simplest problem of this type is that of finding the indefinite integral of a given function <img class="inline-scan" src="../../scans/openings/658-function.png" alt="f(x):" width="184" height="88" style="width:2.181em;height:auto;vertical-align:-0.274em"> to find a function <img class="inline-scan" src="../../scans/openings/658-primitive.png" alt="y = F(x)" width="316" height="82" style="width:3.745em;height:auto;vertical-align:-0.226em"> which satisfies the differential equation <img class="inline-scan" src="../../scans/openings/658-equation.png" alt="y′ − f(x) = 0." width="513" height="89" style="width:6.080em;height:auto;vertical-align:-0.262em"> Furthermore, in Chapter 3, p. 223, we showed that an equation of the form <img class="inline-scan" src="../../scans/openings/658-growth.png" alt="y′ = αy" width="281" height="82" style="width:3.330em;height:auto;vertical-align:-0.191em"> is satisfied by an exponential function <img class="inline-scan" src="../../scans/openings/658-solution.png" alt="y = ceᵅˣ," width="322" height="73" style="width:3.816em;height:auto;vertical-align:-0.216em"> and we characterized the trigonometrical functions by differential equations (p. 312). As we saw in Chapter 4 (e.g., p. 405), differential equations arise in connection with the problems of mechanics, and indeed many branches of pure mathematics and most of applied mathematics depend on differential equations. In this chapter, without going into the general theory, we shall consider the differential equations of the simplest types of vibration. These are not only of theoretical value but are also extremely important in applied mathematics.

It will be convenient to bear in mind the following general ideas and definitions. By a *solution* of a differential equation we mean a function which, when substituted in the differential equation, satisfies the equation “identically”; this means for all values of the independent variable that are being considered. Instead of *solution* the term *integral* is often used: first, because the problem is more or less a generalization of the ordinary problem of integration; secondly, because it frequently happens that the solution is actually found by integration.

<a id="page-659"></a>

## Page 634

[Original page](../../scans/p0659.png)

### 9.1 Vibration Problems of Mechanics and Physics {#chapter-09-s1}

<img class="inline-scan" src="../scans/p0659/i001.png" alt="Original inline notation, page 634" width="95" height="42" style="width:1.118em;height:auto;vertical-align:-0.024em"> *The Simplest Mechanical Vibrations*

The simplest type of mechanical vibration has already been considered in Chapter <img class="inline-scan" src="../../scans/p0659/i002.png" alt="Original inline notation, page 634" width="346" height="86" style="width:4.111em;height:auto;vertical-align:-0.273em"> We there considered a particle of mass <img class="inline-scan" src="../../scans/p0659/i003.png" alt="Original inline notation, page 634" width="64" height="42" style="width:0.760em;height:auto;vertical-align:-0.036em"> which is free to move on the <img class="inline-scan" src="../scans/p0659/i004.png" alt="Original inline notation, page 634" width="203" height="62" style="width:2.412em;height:auto;vertical-align:-0.012em"> and which is brought back to its initial position <img class="inline-scan" src="../../scans/p0659/i005.png" alt="Original inline notation, page 634" width="208" height="61" style="width:2.471em;height:auto;vertical-align:0.000em"> by a restoring force. The magnitude of this restoring force we took to be proportional to the displacement <img class="inline-scan" src="../scans/p0659/i006.png" alt="Original inline notation, page 634" width="181" height="84" style="width:2.150em;height:auto;vertical-align:-0.285em"> in fact, equating it to <img class="inline-scan" src="../scans/p0659/i007.png" alt="Original inline notation, page 634" width="511" height="73" style="width:6.071em;height:auto;vertical-align:-0.154em"> is a positive constant and the negative sign expresses the fact that the force is always directed toward the origin. We shall now assume that there is a frictional force present also and that this frictional force is proportional to the velocity <img class="inline-scan" src="../scans/p0659/i008.png" alt="Original printed text, page 634" width="446" height="84" style="width:5.299em;height:auto;vertical-align:-0.214em"> <img class="inline-scan" src="../scans/p0659/i009.png" alt="Original printed text, page 634" width="549" height="84" style="width:6.523em;height:auto;vertical-align:-0.261em"> <img class="inline-scan" src="../scans/p0659/i010.png" alt="Original printed text, page 634" width="479" height="87" style="width:5.691em;height:auto;vertical-align:-0.309em"> <img class="inline-scan" src="../scans/p0659/i011.png" alt="Original printed text, page 634" width="432" height="82" style="width:5.133em;height:auto;vertical-align:-0.250em"> <img class="inline-scan" src="../scans/p0659/i012.png" alt="Original printed text, page 634" width="472" height="84" style="width:5.608em;height:auto;vertical-align:-0.273em"> an expression of the form <img class="inline-scan" src="../../scans/p0659/i013.png" alt="Original inline notation, page 634" width="164" height="69" style="width:1.949em;height:auto;vertical-align:-0.166em"> with a positive frictional constant <img class="inline-scan" src="../../scans/p0659/i014.png" alt="Original inline notation, page 634" width="50" height="42" style="width:0.594em;height:auto;vertical-align:-0.048em"> Finally, we shall assume that the particle is also acted on by an external force which is a <img class="inline-scan" src="../../scans/p0659/i015.png" alt="Original inline notation, page 634" width="436" height="86" style="width:5.180em;height:auto;vertical-align:-0.273em"> of the time <img class="inline-scan" src="../../scans/p0659/i016.png" alt="Original inline notation, page 634" width="43" height="51" style="width:0.511em;height:auto;vertical-align:-0.012em"> Then by Newton's fundamental law the product of the mass <img class="inline-scan" src="../../scans/p0659/i017.png" alt="Original inline notation, page 634" width="62" height="42" style="width:0.737em;height:auto;vertical-align:0.000em"> and the acceleration <img class="inline-scan" src="../../scans/p0659/i018.png" alt="Original inline notation, page 634" width="42" height="53" style="width:0.499em;height:auto;vertical-align:0.012em"> must be equal to the total force, that is, the elastic force plus the frictional force plus the external force. This is expressed by the equation

[![Original typesetting on page 634, passage 1](../../scans/p0659/b001.png)](../../scans/p0659/b001.png)

This equation governs the motion of the particle. If we recall the previous examples of differential equations, such as the integration

[![Original typesetting on page 634, passage 2](../../scans/p0659/b002.png)](../../scans/p0659/b002.png)

we observe that these problems have an infinite number of distinct solutions. Here too we shall find that there are an infinite number of solutions, a fact expressed in the following way. It is possible to find a *general solution* or *complete integral* <img class="inline-scan" src="../scans/p0659/i019.png" alt="Original inline notation, page 634" width="125" height="79" style="width:1.471em;height:auto;vertical-align:-0.212em"> of the differential equation, depending not only <img class="inline-scan" src="../scans/p0659/i020.png" alt="Original inline notation, page 634" width="100" height="43" style="width:1.188em;height:auto;vertical-align:-0.024em"> the independent variable <img class="inline-scan" src="../scans/p0659/i021.png" alt="Original inline notation, page 634" width="24" height="51" style="width:0.285em;height:auto;vertical-align:-0.012em"> but also on two arbitrary parameters <img class="inline-scan" src="../scans/p0659/i022.png" alt="Original inline notation, page 634" width="335" height="77" style="width:3.980em;height:auto;vertical-align:-0.202em"> called the *constants of integration.* Assigning special values to these constants we obtain a particular solution, and *every* solution can be found by assigning special values to these constants.

This fact is quite understandable <img class="inline-scan" src="../scans/p0659/i023.png" alt="Original inline notation, page 634" width="575" height="81" style="width:6.832em;height:auto;vertical-align:-0.261em"> We cannot expect that the differential equation alone <img class="inline-scan" src="../scans/p0659/i024.png" alt="Original inline notation, page 634" width="118" height="57" style="width:1.402em;height:auto;vertical-align:-0.012em"> determine the motion completely. On the contrary, it is plausible that at a given instant, say at the time <img class="inline-scan" src="../../scans/p0659/i025.png" alt="Original inline notation, page 634" width="194" height="67" style="width:2.305em;height:auto;vertical-align:-0.143em"> we should be able to choose the initial position <img class="inline-scan" src="../../scans/p0659/i026.png" alt="Original inline notation, page 634" width="306" height="74" style="width:3.636em;height:auto;vertical-align:-0.178em"> and the initial velocity <img class="inline-scan" src="../../scans/p0659/i027.png" alt="Original inline notation, page 634" width="308" height="76" style="width:3.659em;height:auto;vertical-align:-0.214em"> (in short, the *initial state)* arbitrarily; in other words, at time <img class="inline-scan" src="../../scans/p0659/i028.png" alt="Original inline notation, page 634" width="177" height="58" style="width:2.103em;height:auto;vertical-align:-0.012em"> we should be able to start the particle from any initial position with any velocity. This being done, we may expect the rest of the

<a id="page-660"></a>

## Page 635

[Original page](../../scans/p0660.png)

motion to be completely determined. The two arbitrary constants <img class="inline-scan" src="../scans/p0660/i001.png" alt="Original inline notation, page 635" width="283" height="73" style="width:3.297em;height:auto;vertical-align:-0.198em"> in the general solution are just enough to enable us to select the particular solution which fits these initial conditions. In the next section we shall see that this can be done in one way only.

If no external force is present, that is, if <img class="inline-scan" src="../../scans/p0660/i002.png" alt="Original inline notation, page 635" width="327" height="84" style="width:3.810em;height:auto;vertical-align:-0.245em"> the motion is called a *free motion.* The differential equation is then said to be <img class="inline-scan" src="../scans/p0660/i003.png" alt="Original inline notation, page 635" width="731" height="85" style="width:8.517em;height:auto;vertical-align:-0.291em"> is not equal to zero for all values of <img class="inline-scan" src="../../scans/p0660/i004.png" alt="Original inline notation, page 635" width="44" height="64" style="width:0.513em;height:auto;vertical-align:-0.163em"> we say that the motion is *forced* and that the differential equation is *nonhomogeneous.* The term <img class="inline-scan" src="../../scans/p0660/i005.png" alt="Original inline notation, page 635" width="141" height="84" style="width:1.643em;height:auto;vertical-align:-0.268em"> is also occasionally referred to as the <img class="inline-scan" src="../scans/p0660/i006.png" alt="Original inline notation, page 635" width="146" height="64" style="width:1.701em;height:auto;vertical-align:-0.268em">

*turbation term.*

[![Original typesetting on page 635, passage 1](../../scans/p0660/b001.png)](../../scans/p0660/b001.png)

A mechanical system of the simple type described can physically be realized only approximately. An example is offered by the

[![Original typesetting on page 635, passage 2, including Figure 9.1](../../scans/p0660/b002.png)](../../scans/p0660/b002.png)

acted on by an external electromotive force <img class="inline-scan" src="../../scans/p0660/i007.png" alt="Original inline notation, page 635" width="130" height="85" style="width:1.515em;height:auto;vertical-align:-0.233em"> which is known as a function of the time <img class="inline-scan" src="../../scans/p0660/i008.png" alt="Original inline notation, page 635" width="44" height="62" style="width:0.513em;height:auto;vertical-align:-0.151em"> such as the voltage supplied by a dynamo or the voltage due to electric waves. In order to describe the process taking place in the circuit we denote the voltage across the condenser by <img class="inline-scan" src="../scans/p0660/i009.png" alt="Original inline notation, page 635" width="206" height="82" style="width:2.400em;height:auto;vertical-align:-0.233em"> the charge in the condenser by <img class="inline-scan" src="../../scans/p0660/i010.png" alt="Original inline notation, page 635" width="77" height="76" style="width:0.897em;height:auto;vertical-align:-0.198em"> These quantities are then connected

[![Original typesetting on page 635, passage 3](../../scans/p0660/b003.png)](../../scans/p0660/b003.png)

<img class="inline-scan" src="../../scans/p0660/i011.png" alt="Original inline notation, page 635" width="59" height="59" style="width:0.687em;height:auto;vertical-align:-0.012em"> is a function of the time, is defined as the rate of change of the charge per unit time, that is, as the rate at which the charge on the condenser

[![Original typesetting on page 635, passage 4](../../scans/p0660/b004.png)](../../scans/p0660/b004.png)

product of the current and the resistance is equal to the electromotive force (voltage); that is, it is equal to the condenser voltage <img class="inline-scan" src="../../scans/p0660/i012.png" alt="Original inline notation, page 635" width="59" height="59" style="width:0.687em;height:auto;vertical-align:0.012em"> minus the counter electromotive force due to self-induction plus the external

[![Original typesetting on page 635, passage 5](../../scans/p0660/b005.png)](../../scans/p0660/b005.png)

<img class="inline-scan" src="../../scans/p0660/i013.png" alt="Original inline notation, page 635" width="269" height="85" style="width:3.134em;height:auto;vertical-align:-0.221em"> which is satisfied by the voltage in the circuit. We see therefore

<a id="page-661"></a>

## Page 636

[Original page](../../scans/p0661.png)

that we have obtained a differential equation of exactly type <img class="inline-scan" src="../../scans/p0661/i001.png" alt="Original inline notation, page 636" width="115" height="80" style="width:1.340em;height:auto;vertical-align:-0.210em"> Instead of the mass we have the inductance, instead of the frictional force, the resistance, and instead of the elastic constant, the reciprocal of the capacity, whereas the external electromotive force (apart from a constant factor) corresponds to the external force. If the electromotive force is zero, the differential equation is homogeneous.

If we multiply both sides of the differential equation by <img class="inline-scan" src="../scans/p0661/i002.png" alt="Original inline notation, page 636" width="349" height="84" style="width:4.066em;height:auto;vertical-align:-0.210em"> <img class="inline-scan" src="../scans/p0661/i003.png" alt="Original printed text, page 636" width="606" height="64" style="width:7.060em;height:auto;vertical-align:-0.047em"> <img class="inline-scan" src="../scans/p0661/i004.png" alt="Original printed text, page 636" width="489" height="84" style="width:5.697em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0661/i005.png" alt="Original printed text, page 636" width="562" height="75" style="width:6.548em;height:auto;vertical-align:-0.163em"> <img class="inline-scan" src="../scans/p0661/i006.png" alt="Original printed text, page 636" width="736" height="64" style="width:8.575em;height:auto;vertical-align:-0.023em"> corresponding equation

[![Original typesetting on page 636, passage 1](../../scans/p0661/b001.png)](../../scans/p0661/b001.png)

which differs from the equation for the voltage on the right-hand side only, and for free oscillations <img class="inline-scan" src="../../scans/p0661/i007.png" alt="Original inline notation, page 636" width="268" height="84" style="width:3.122em;height:auto;vertical-align:-0.221em"> has identically the same form.

### 9.2 Solution of the Homogeneous Equation. Free Oscillations {#chapter-09-s2}

[![Original typesetting on page 636, passage 2](../../scans/p0661/b002.png)](../../scans/p0661/b002.png)

<img class="inline-scan" src="../scans/p0661/i008.png" alt="Original printed text, page 636" width="851" height="64" style="width:10.012em;height:auto;vertical-align:-0.047em">

We can easily obtain a solution of the homogeneous equation <img class="inline-scan" src="../../scans/p0661/i009.png" alt="Original inline notation, page 636" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.210em">

[![Original typesetting on page 636, passage 3](../../scans/p0661/b003.png)](../../scans/p0661/b003.png)

solution. If we substitute this tentative solution and its derivatives <img class="inline-scan" src="../scans/p0661/i012.png" alt="Original printed text, page 636" width="758" height="79" style="width:8.831em;height:auto;vertical-align:-0.186em"> <img class="inline-scan" src="../scans/p0661/i013.png" alt="Original printed text, page 636" width="508" height="63" style="width:5.918em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0661/i014.png" alt="Original printed text, page 636" width="455" height="84" style="width:5.301em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/p0661/i015.png" alt="Original printed text, page 636" width="715" height="64" style="width:8.330em;height:auto;vertical-align:-0.035em"> <img class="inline-scan" src="../scans/p0661/i016.png" alt="Original inline notation, page 636" width="344" height="79" style="width:4.008em;height:auto;vertical-align:-0.175em"> we obtain the quadratic equation.

[![Original typesetting on page 636, passage 4](../../scans/p0661/b004.png)](../../scans/p0661/b004.png)

<img class="inline-scan" src="../scans/p0661/i017.png" alt="Original inline notation, page 636" width="187" height="65" style="width:2.179em;height:auto;vertical-align:-0.047em"> The roots of this equation are

[![Original typesetting on page 636, passage 5](../../scans/p0661/b005.png)](../../scans/p0661/b005.png)

a particular solution of the differential equation, as we see by carrying out the calculations in the reverse direction. Three different cases can now occur:

[![Original typesetting on page 636, passage 6](../../scans/p0661/b006.png)](../../scans/p0661/b006.png)

and unequal, and we have two solutions of the differential equation,

[![Original typesetting on page 636, passage 7](../../scans/p0661/b007.png)](../../scans/p0661/b007.png)

With the help of these two solutions we can at once construct a solution in which two arbitrary constants are present. For after differentiation we see that

[![Original typesetting on page 636, passage 8](../../scans/p0661/b008.png)](../../scans/p0661/b008.png)

<a id="page-662"></a>

## Page 637

[Original page](../../scans/p0662.png)

is also a solution of the differential equation. In Section <img class="inline-scan" src="../../scans/p0662/i001.png" alt="Original inline notation, page 637" width="99" height="61" style="width:1.153em;height:auto;vertical-align:-0.012em"> we shall show that this expression is in fact the most general solution of the equation; that is, that we can obtain <img class="inline-scan" src="../scans/p0662/i002.png" alt="Original inline notation, page 637" width="181" height="64" style="width:2.109em;height:auto;vertical-align:-0.268em"> solution of the equation by substituting suitable numerical values for <img class="inline-scan" src="../scans/p0662/i003.png" alt="Original inline notation, page 637" width="329" height="77" style="width:3.833em;height:auto;vertical-align:-0.186em">

[![Original typesetting on page 637, passage 1](../../scans/p0662/b001.png)](../../scans/p0662/b001.png)

to begin with we have, apart from a constant factor, only the one

[![Original typesetting on page 637, passage 2](../../scans/p0662/b002.png)](../../scans/p0662/b002.png)

function

[![Original typesetting on page 637, passage 3](../../scans/p0662/b003.png)](../../scans/p0662/b003.png)

and by substitution we see that the differential equation

[![Original typesetting on page 637, passage 4](../../scans/p0662/b004.png)](../../scans/p0662/b004.png)

is satisfied. Then the expression

[![Original typesetting on page 637, passage 5](../../scans/p0662/b005.png)](../../scans/p0662/b005.png)

again gives us a solution of the differential equation with two arbitrary constants of integration <img class="inline-scan" src="../scans/p0662/i004.png" alt="Original inline notation, page 637" width="323" height="78" style="width:3.763em;height:auto;vertical-align:-0.198em">

[![Original typesetting on page 637, passage 6](../../scans/p0662/b006.png)](../../scans/p0662/b006.png)

solutions of the differential equation in complex form, given by the

[![Original typesetting on page 637, passage 7](../../scans/p0662/b007.png)](../../scans/p0662/b007.png)

formula

[![Original typesetting on page 637, passage 8](../../scans/p0662/b008.png)](../../scans/p0662/b008.png)

gives us for the real and imaginary parts of the complex solution <img class="inline-scan" src="../scans/p0662/i005.png" alt="Original inline notation, page 637" width="203" height="59" style="width:2.365em;height:auto;vertical-align:-0.198em"> the one hand the expressions

[![Original typesetting on page 637, passage 9](../../scans/p0662/b009.png)](../../scans/p0662/b009.png)

and on the other hand, the representation

[![Original typesetting on page 637, passage 10](../../scans/p0662/b010.png)](../../scans/p0662/b010.png)

From the second form of representation we see that <img class="inline-scan" src="../scans/p0662/i006.png" alt="Original inline notation, page 637" width="306" height="78" style="width:3.565em;height:auto;vertical-align:-0.186em"> are (real) solutions of the differential equation. To verify this directly by differentiation and substitution is a simple exercise.

[![Original typesetting on page 637, passage 11](../../scans/p0662/b011.png)](../../scans/p0662/b011.png)

<a id="page-663"></a>

## Page 638

[Original page](../../scans/p0663.png)

[![Original typesetting on page 638, passage 1](../scans/p0663/b001.png)](../scans/p0663/b001.png)

solution

[![Original typesetting on page 638, passage 2](../../scans/p0663/b002.png)](../../scans/p0663/b002.png)

with two arbitrary constants <img class="inline-scan" src="../scans/p0663/i001.png" alt="Original inline notation, page 638" width="344" height="78" style="width:4.212em;height:auto;vertical-align:-0.220em"> This may also be written in the form

[![Original typesetting on page 638, passage 3](../../scans/p0663/b003.png)](../../scans/p0663/b003.png)

We recall that we have already met this solution for the special

[![Original typesetting on page 638, passage 4](../../scans/p0663/b004.png)](../../scans/p0663/b004.png)

<img class="inline-scan" src="../../scans/p0663/i002.png" alt="Original inline notation, page 638" width="60" height="61" style="width:0.727em;height:auto;vertical-align:-0.024em"> *Interpretation of the Solution*

[![Original typesetting on page 638, passage 5](../../scans/p0663/b005.png)](../../scans/p0663/b005.png)

the exponential curve or by the graph of the function <img class="inline-scan" src="../../scans/p0663/i003.png" alt="Original inline notation, page 638" width="270" height="81" style="width:3.306em;height:auto;vertical-align:-0.159em"> which for large values of <img class="inline-scan" src="../../scans/p0663/i004.png" alt="Original inline notation, page 638" width="24" height="51" style="width:0.294em;height:auto;vertical-align:-0.012em"> resembles the exponential curve, or by the superposition of such curves. In these cases the process is aperiodic; that is, as the time increases the "distance" <img class="inline-scan" src="../../scans/p0663/i005.png" alt="Original inline notation, page 638" width="41" height="39" style="width:0.502em;height:auto;vertical-align:0.024em"> approaches the value <img class="inline-scan" src="../scans/p0663/i006.png" alt="Original inline notation, page 638" width="581" height="83" style="width:7.114em;height:auto;vertical-align:-0.282em"> without oscillating about the value <img class="inline-scan" src="../../scans/p0663/i007.png" alt="Original inline notation, page 638" width="224" height="61" style="width:2.743em;height:auto;vertical-align:-0.012em"> The motion therefore is not oscillatory. The effect of friction or *damping* is so great that it prevents the elastic force from setting up oscillatory motions.

It is quite different for <img class="inline-scan" src="../../scans/p0663/i008.png" alt="Original inline notation, page 638" width="392" height="101" style="width:4.800em;height:auto;vertical-align:-0.159em"> where the damping is so small that

[![Original typesetting on page 638, passage 6](../../scans/p0663/b006.png)](../../scans/p0663/b006.png)

here gives us *damped harmonic oscillations.* These are oscillations which

[![Original typesetting on page 638, passage 7, including Figure 9.2](../../scans/p0663/b007.png)](../../scans/p0663/b007.png)

oscillation of this kind is illustrated in Fig. <img class="inline-scan" src="../../scans/p0663/i009.png" alt="Original inline notation, page 638" width="121" height="60" style="width:1.482em;height:auto;vertical-align:-0.012em"> As before, we call the

[![Original typesetting on page 638, passage 8](../../scans/p0663/b008.png)](../../scans/p0663/b008.png)

<img class="inline-scan" src="../scans/p0663/i010.png" alt="Original printed text, page 638" width="780" height="87" style="width:9.551em;height:auto;vertical-align:-0.269em"> <img class="inline-scan" src="../scans/p0663/i011.png" alt="Original printed text, page 638" width="452" height="83" style="width:5.535em;height:auto;vertical-align:-0.257em"> <img class="inline-scan" src="../scans/p0663/i012.png" alt="Original printed text, page 638" width="517" height="62" style="width:6.331em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0663/i013.png" alt="Original printed text, page 638" width="659" height="85" style="width:8.069em;height:auto;vertical-align:-0.269em"> phase displacement. For the special case <img class="inline-scan" src="../../scans/p0663/i014.png" alt="Original inline notation, page 638" width="200" height="61" style="width:2.449em;height:auto;vertical-align:0.000em"> we again obtain simple

[![Original typesetting on page 638, passage 9](../../scans/p0663/b009.png)](../../scans/p0663/b009.png)

*frequency* of the undamped oscillatory system.

<a id="page-664"></a>

## Page 639

[Original page](../../scans/p0664.png)

<img class="inline-scan" src="../../scans/p0664/i001.png" alt="Original inline notation, page 639" width="56" height="41" style="width:0.659em;height:auto;vertical-align:-0.012em"> *Fulfilment of Given Initial Conditions.*

*Uniqueness of the Solution*

We have still to show that the solution with the two constants <img class="inline-scan" src="../scans/p0664/i002.png" alt="Original inline notation, page 639" width="219" height="79" style="width:2.576em;height:auto;vertical-align:-0.224em"> <img class="inline-scan" src="../../scans/p0664/i003.png" alt="Original inline notation, page 639" width="61" height="56" style="width:0.718em;height:auto;vertical-align:-0.188em"> can be made to fit any preassigned initial state, and also that it represents all the possible solutions of the equation. Suppose that we have to find a solution which at time <img class="inline-scan" src="../../scans/p0664/i004.png" alt="Original inline notation, page 639" width="191" height="60" style="width:2.247em;height:auto;vertical-align:0.000em"> satisfies the initial conditions <img class="inline-scan" src="../scans/p0664/i005.png" alt="Original printed text, page 639" width="961" height="79" style="width:11.306em;height:auto;vertical-align:-0.224em"> <img class="inline-scan" src="../scans/p0664/i006.png" alt="Original printed text, page 639" width="915" height="78" style="width:10.765em;height:auto;vertical-align:-0.212em"> <img class="inline-scan" src="../scans/p0664/i007.png" alt="Original printed text, page 639" width="571" height="85" style="width:6.718em;height:auto;vertical-align:-0.294em"> Then in case <img class="inline-scan" src="../../scans/p0664/i008.png" alt="Original inline notation, page 639" width="24" height="59" style="width:0.282em;height:auto;vertical-align:-0.012em"> of Section <img class="inline-scan" src="../../scans/p0664/i009.png" alt="Original inline notation, page 639" width="431" height="86" style="width:5.071em;height:auto;vertical-align:-0.294em"> we must put

[![Original typesetting on page 639, passage 1](../../scans/p0664/b001.png)](../../scans/p0664/b001.png)

For the constants <img class="inline-scan" src="../scans/p0664/i010.png" alt="Original inline notation, page 639" width="317" height="77" style="width:3.729em;height:auto;vertical-align:-0.188em"> we accordingly have two linear equations, and these have the unique solutions

[![Original typesetting on page 639, passage 2](../../scans/p0664/b002.png)](../../scans/p0664/b002.png)

In case <img class="inline-scan" src="../../scans/p0664/i011.png" alt="Original inline notation, page 639" width="39" height="60" style="width:0.459em;height:auto;vertical-align:-0.012em"> the same process gives the two linear equations

[![Original typesetting on page 639, passage 3](../../scans/p0664/b003.png)](../../scans/p0664/b003.png)

<img class="inline-scan" src="../scans/p0664/i012.png" alt="Original inline notation, page 639" width="779" height="76" style="width:9.165em;height:auto;vertical-align:-0.176em"> can again be uniquely determined. Finally, in <img class="inline-scan" src="../scans/p0664/i013.png" alt="Original inline notation, page 639" width="207" height="61" style="width:2.435em;height:auto;vertical-align:-0.035em"> the equations determining the constants take the form

[![Original typesetting on page 639, passage 4](../../scans/p0664/b004.png)](../../scans/p0664/b004.png)

with the solutions

[![Original typesetting on page 639, passage 5](../../scans/p0664/b005.png)](../../scans/p0664/b005.png)

Thus we have shown that the general solutions can be made to fit any arbitrary initial conditions. We have still to show that there is no other solution. For this we need show only that for a given initial state there can never be two different solutions.

[![Original typesetting on page 639, passage 6](../../scans/p0664/b006.png)](../../scans/p0664/b006.png)

would also be a solution of the differential equation, and we should <img class="inline-scan" src="../scans/p0664/i014.png" alt="Original inline notation, page 639" width="884" height="80" style="width:10.400em;height:auto;vertical-align:-0.188em"> This solution would therefore correspond to <img class="inline-scan" src="../scans/p0664/i015.png" alt="Original printed text, page 639" width="522" height="65" style="width:6.141em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0664/i016.png" alt="Original printed text, page 639" width="431" height="75" style="width:5.071em;height:auto;vertical-align:-0.141em"> <img class="inline-scan" src="../scans/p0664/i017.png" alt="Original printed text, page 639" width="457" height="75" style="width:5.376em;height:auto;vertical-align:-0.141em"> <img class="inline-scan" src="../scans/p0664/i018.png" alt="Original printed text, page 639" width="973" height="65" style="width:11.447em;height:auto;vertical-align:-0.024em">

<a id="page-665"></a>

## Page 640

[Original page](../../scans/p0665.png)

particle is in its position of rest and has zero velocity. We must show that it can never set itself in motion. To do this we multiply both sides

[![Original typesetting on page 640, passage 1](../../scans/p0665/b001.png)](../../scans/p0665/b001.png)

<img class="inline-scan" src="../scans/p0665/i001.png" alt="Original printed text, page 640" width="1227" height="79" style="width:14.295em;height:auto;vertical-align:-0.221em">

[![Original typesetting on page 640, passage 2](../../scans/p0665/b002.png)](../../scans/p0665/b002.png)

This equation, however, would yield a contradiction if at any time

[![Original typesetting on page 640, passage 3](../../scans/p0665/b003.png)](../../scans/p0665/b003.png)

### 9.3 The Nonhomogeneous Equation. Forced Oscillations {#chapter-09-s3}

[![Original typesetting on page 640, passage 4](../../scans/p0665/b004.png)](../../scans/p0665/b004.png)

Before proceeding to the solution of the problem when an external <img class="inline-scan" src="../scans/p0665/i002.png" alt="Original inline notation, page 640" width="334" height="84" style="width:3.891em;height:auto;vertical-align:-0.268em"> is present, that is, to the solution of the nonhomogeneous equation, we make the following remark.

If *wand* <img class="inline-scan" src="../../scans/p0665/i003.png" alt="Original inline notation, page 640" width="33" height="40" style="width:0.384em;height:auto;vertical-align:0.000em"> are two solutions of the nonhomogeneous equation, the

[![Original typesetting on page 640, passage 5](../../scans/p0665/b005.png)](../../scans/p0665/b005.png)

<img class="inline-scan" src="../scans/p0665/i004.png" alt="Original printed text, page 640" width="894" height="98" style="width:10.416em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0665/i005.png" alt="Original printed text, page 640" width="1057" height="84" style="width:12.315em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0665/i006.png" alt="Original printed text, page 640" width="478" height="63" style="width:5.569em;height:auto;vertical-align:-0.023em"> geneous equation and <img class="inline-scan" src="../../scans/p0665/i007.png" alt="Original inline notation, page 640" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.012em"> a solution of the nonhomogeneous equation,

[![Original typesetting on page 640, passage 6](../../scans/p0665/b006.png)](../../scans/p0665/b006.png)

<img class="inline-scan" src="../scans/p0665/i008.png" alt="Original printed text, page 640" width="560" height="63" style="width:6.524em;height:auto;vertical-align:-0.035em"> <img class="inline-scan" src="../scans/p0665/i009.png" alt="Original printed text, page 640" width="602" height="63" style="width:7.014em;height:auto;vertical-align:-0.035em"> <img class="inline-scan" src="../scans/p0665/i010.png" alt="Original printed text, page 640" width="771" height="84" style="width:8.983em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0665/i011.png" alt="Original printed text, page 640" width="444" height="83" style="width:5.173em;height:auto;vertical-align:-0.268em"> <img class="inline-scan" src="../scans/p0665/i012.png" alt="Original inline notation, page 640" width="350" height="62" style="width:4.078em;height:auto;vertical-align:-0.012em"> its solutions by adding the complete integral of the homogeneous equation. We therefore need find only a *single* solution of the nonhomogeneous equation. Physically this means that if we have a forced oscillation due to an external force, and superpose on it an arbitrary free oscillation, represented by a solution of the homogeneous equation, we obtain a phenomenon which satisfies the same nonhomogeneous equation as the original forced oscillation. If a frictional force is present, the free motion in the case of oscillatory motion must fade out as time goes on because of the damping factor <img class="inline-scan" src="../../scans/p0665/i013.png" alt="Original inline notation, page 640" width="249" height="66" style="width:2.901em;height:auto;vertical-align:-0.023em"> Hence for a

[![Original typesetting on page 640, passage 7](../../scans/p0665/b007.png)](../../scans/p0665/b007.png)

<img class="inline-scan" src="../../scans/p0665/i014.png" alt="Original inline notation, page 640" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.300em"> Often called a *particular integral* or particular solution.

<a id="page-666"></a>

## Page 641

[Original page](../../scans/p0666.png)

given forced vibration with friction it is immaterial what free vibration we superpose; the motion will always tend to the same final state as time goes on.

Second, we notice that the effect of a force <img class="inline-scan" src="../../scans/p0666/i001.png" alt="Original inline notation, page 641" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.288em"> can be split up in the same way as the force itself. By this we mean the following: if <img class="inline-scan" src="../../scans/p0666/i002.png" alt="Original inline notation, page 641" width="666" height="86" style="width:7.992em;height:auto;vertical-align:-0.264em"> are three functions such that

[![Original typesetting on page 641, passage 1](../../scans/p0666/b001.png)](../../scans/p0666/b001.png)

and if <img class="inline-scan" src="../../scans/p0666/i003.png" alt="Original inline notation, page 641" width="348" height="79" style="width:4.176em;height:auto;vertical-align:-0.204em"> is a solution of the differential equation <img class="inline-scan" src="../../scans/p0666/i004.png" alt="Original inline notation, page 641" width="419" height="66" style="width:5.028em;height:auto;vertical-align:-0.084em">

[![Original typesetting on page 641, passage 2](../../scans/p0666/b002.png)](../../scans/p0666/b002.png)

A corresponding statement, of course, holds if <img class="inline-scan" src="../../scans/p0666/i005.png" alt="Original inline notation, page 641" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.288em"> consists of any number of terms. This simple but important fact is called the *prin-* <img class="inline-scan" src="../scans/p0666/i006.png" alt="Original inline notation, page 641" width="301" height="86" style="width:3.612em;height:auto;vertical-align:-0.312em"> *superposition.* The proof follows from a glance at the equation itself. By subdividing the function <img class="inline-scan" src="../../scans/p0666/i007.png" alt="Original inline notation, page 641" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.276em"> into two or more terms we can thus split the differential equation into several equations, which in certain circumstances may be easier to manipulate.

[![Original typesetting on page 641, passage 3](../../scans/p0666/b003.png)](../../scans/p0666/b003.png)

a periodic external force can be resolved into purely periodic com<img class="inline-scan" src="../scans/p0666/i008.png" alt="Original printed text, page 641" width="819" height="84" style="width:9.828em;height:auto;vertical-align:-0.300em"> <img class="inline-scan" src="../scans/p0666/i009.png" alt="Original printed text, page 641" width="480" height="62" style="width:5.760em;height:auto;vertical-align:-0.036em"> <img class="inline-scan" src="../scans/p0666/i010.png" alt="Original printed text, page 641" width="1096" height="77" style="width:13.152em;height:auto;vertical-align:-0.192em"> approximated to as closely as we please by a sum of a finite number of purely periodic functions. It is therefore sufficient to find the solution <img class="inline-scan" src="../scans/p0666/i011.png" alt="Original inline notation, page 641" width="199" height="63" style="width:2.388em;height:auto;vertical-align:-0.024em"> differential equation subject to the assumption that the right-hand side has the form

[![Original typesetting on page 641, passage 4](../../scans/p0666/b004.png)](../../scans/p0666/b004.png)

<img class="inline-scan" src="../scans/p0666/i012.png" alt="Original inline notation, page 641" width="633" height="74" style="width:7.596em;height:auto;vertical-align:-0.156em"> are arbitrary constants.

Instead of working with these trigonometric functions, we can obtain the solution more simply and neatly if we use complex notation. <img class="inline-scan" src="../scans/p0666/i013.png" alt="Original inline notation, page 641" width="725" height="86" style="width:8.700em;height:auto;vertical-align:-0.276em"> and the principle of superposition shows that we need only consider the differential equation

[![Original typesetting on page 641, passage 5](../../scans/p0666/b005.png)](../../scans/p0666/b005.png)

where by <img class="inline-scan" src="../../scans/p0666/i014.png" alt="Original inline notation, page 641" width="34" height="42" style="width:0.408em;height:auto;vertical-align:0.012em"> we mean an arbitrary real or complex constant. Such a differential equation actually represents two real differential equations. For if we split the right-hand side into two terms by taking, for

[![Original typesetting on page 641, passage 6](../../scans/p0666/b006.png)](../../scans/p0666/b006.png)

<img class="inline-scan" src="../../scans/p0666/i015.png" alt="Original inline notation, page 641" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.286em"> Provided that it is continuous and sectionally smooth <img class="inline-scan" src="../../scans/p0666/i016.png" alt="Original inline notation, page 641" width="247" height="73" style="width:3.368em;height:auto;vertical-align:-0.314em"> which is the most important case in physics.

<a id="page-667"></a>

## Page 642

[Original page](../../scans/p0667.png)

[![Original typesetting on page 642, passage 1](../../scans/p0667/b001.png)](../../scans/p0667/b001.png)

of the *complex* differential equation. Conversely, if we first solve the differential equations in complex form, the real part of the solution gives us the function <img class="inline-scan" src="../../scans/p0667/i001.png" alt="Original inline notation, page 642" width="68" height="58" style="width:0.808em;height:auto;vertical-align:-0.178em"> and the imaginary part the function <img class="inline-scan" src="../../scans/p0667/i002.png" alt="Original inline notation, page 642" width="88" height="58" style="width:1.046em;height:auto;vertical-align:-0.214em">

<img class="inline-scan" src="../../scans/p0667/i003.png" alt="Original inline notation, page 642" width="62" height="62" style="width:0.729em;height:auto;vertical-align:0.012em"> *Solution of the Nonhomogeneous Equation*

We solve Equation <img class="inline-scan" src="../../scans/p0667/i004.png" alt="Original inline notation, page 642" width="96" height="79" style="width:1.141em;height:auto;vertical-align:-0.178em"> by a device suggested naturally by intuition. We assume that <img class="inline-scan" src="../../scans/p0667/i005.png" alt="Original inline notation, page 642" width="36" height="41" style="width:0.428em;height:auto;vertical-align:0.012em"> is real and (for the time being) that <img class="inline-scan" src="../../scans/p0667/i006.png" alt="Original inline notation, page 642" width="216" height="68" style="width:2.566em;height:auto;vertical-align:-0.119em"> We now <img class="inline-scan" src="../scans/p0667/i007.png" alt="Original printed text, page 642" width="537" height="83" style="width:6.380em;height:auto;vertical-align:-0.238em"> <img class="inline-scan" src="../scans/p0667/i008.png" alt="Original printed text, page 642" width="485" height="64" style="width:5.762em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../scans/p0667/i009.png" alt="Original printed text, page 642" width="548" height="64" style="width:6.511em;height:auto;vertical-align:-0.024em"> <img class="inline-scan" src="../scans/p0667/i010.png" alt="Original printed text, page 642" width="455" height="63" style="width:5.406em;height:auto;vertical-align:-0.036em"> <img class="inline-scan" src="../scans/p0667/i011.png" alt="Original printed text, page 642" width="375" height="83" style="width:4.455em;height:auto;vertical-align:-0.285em"> the periodic external force, and we accordingly attempt to find a solution of the differential equation in the form

[![Original typesetting on page 642, passage 2](../../scans/p0667/b002.png)](../../scans/p0667/b002.png)

where we have only to determine the factor <img class="inline-scan" src="../../scans/p0667/i012.png" alt="Original inline notation, page 642" width="68" height="55" style="width:0.808em;height:auto;vertical-align:-0.154em"> which is independent of the time. If we substitute this expression and its derivatives <img class="inline-scan" src="../../scans/p0667/i013.png" alt="Original inline notation, page 642" width="135" height="56" style="width:1.604em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../../scans/p0667/i014.png" alt="Original inline notation, page 642" width="826" height="75" style="width:9.814em;height:auto;vertical-align:-0.131em"> in the differential equation and remove the common factor <img class="inline-scan" src="../../scans/p0667/i015.png" alt="Original inline notation, page 642" width="129" height="64" style="width:1.533em;height:auto;vertical-align:0.000em"> we obtain the equation

[![Original typesetting on page 642, passage 3](../../scans/p0667/b003.png)](../../scans/p0667/b003.png)

Conversely, we see that for this value of <img class="inline-scan" src="../../scans/p0667/i016.png" alt="Original inline notation, page 642" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.012em"> the expression <img class="inline-scan" src="../scans/p0667/i017.png" alt="Original inline notation, page 642" width="269" height="66" style="width:3.196em;height:auto;vertical-align:-0.024em"> actually a solution of the differential equation. To express the meaning of this result clearly, however, we must perform a few transformations.

We begin by writing the complex factor <img class="inline-scan" src="../../scans/p0667/i018.png" alt="Original inline notation, page 642" width="44" height="43" style="width:0.523em;height:auto;vertical-align:0.000em"> in the form

[![Original typesetting on page 642, passage 4](../../scans/p0667/b004.png)](../../scans/p0667/b004.png)

where the positive "distortion factor" <img class="inline-scan" src="../../scans/p0667/i019.png" alt="Original inline notation, page 642" width="42" height="39" style="width:0.499em;height:auto;vertical-align:-0.012em"> and the "phase displacement"

[![Original typesetting on page 642, passage 5](../../scans/p0667/b005.png)](../../scans/p0667/b005.png)

equations

[![Original typesetting on page 642, passage 6](../../scans/p0667/b006.png)](../../scans/p0667/b006.png)

With this notation our solution takes the form

[![Original typesetting on page 642, passage 7](../../scans/p0667/b007.png)](../../scans/p0667/b007.png)

and the meaning of the result is as follows: to the force <img class="inline-scan" src="../scans/p0667/i020.png" alt="Original inline notation, page 642" width="481" height="64" style="width:5.715em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 642, passage 8](../../scans/p0667/b008.png)](../../scans/p0667/b008.png)

<a id="page-668"></a>

## Page 643

[Original page](../../scans/p0668.png)

Hence we see that the effect is a function of the same type as the force, that is, an undamped oscillation. This oscillation differs from the oscillation representing the force in that the amplitude is increased in the ratio <img class="inline-scan" src="../scans/p0668/i001.png" alt="Original inline notation, page 643" width="149" height="59" style="width:1.788em;height:auto;vertical-align:-0.024em"> and the phase is altered by the angle <img class="inline-scan" src="../../scans/p0668/i002.png" alt="Original inline notation, page 643" width="115" height="64" style="width:1.380em;height:auto;vertical-align:-0.048em"> Of course, it is easy to obtain the same result without using the complex notation, but at the cost of somewhat longer calculations.

According to the remark at the beginning of this section, by finding this one solution we have completely solved the problem; for by superposing any free oscillation we can obtain the most general forced

[![Original typesetting on page 643, passage 1](../../scans/p0668/b001.png)](../../scans/p0668/b001.png)

Collecting the results, we state the following: *The complete integral of the differential equation*

[![Original typesetting on page 643, passage 2](../../scans/p0668/b002.png)](../../scans/p0668/b002.png)

The constants in this general solution leave us the possibility of making the solution suit an arbitrary initial state, that is, for arbitrarily assigned values of <img class="inline-scan" src="../scans/p0668/i003.png" alt="Original inline notation, page 643" width="316" height="78" style="width:3.792em;height:auto;vertical-align:-0.192em"> the constants can be chosen in such a way

[![Original typesetting on page 643, passage 3](../../scans/p0668/b003.png)](../../scans/p0668/b003.png)

<img class="inline-scan" src="../scans/p0668/i004.png" alt="Original printed text, page 643" width="871" height="62" style="width:10.665em;height:auto;vertical-align:-0.024em">

[![Original typesetting on page 643, passage 4](../../scans/p0668/b004.png)](../../scans/p0668/b004.png)

To acquire a grasp of the solution which we have obtained and of its significance in applications, we shall study the distortion factor <img class="inline-scan" src="../scans/p0668/i005.png" alt="Original inline notation, page 643" width="210" height="44" style="width:2.520em;height:auto;vertical-align:-0.036em"> function of the "exciting frequency" <img class="inline-scan" src="../../scans/p0668/i006.png" alt="Original inline notation, page 643" width="75" height="52" style="width:0.900em;height:auto;vertical-align:-0.168em"> that is, the function

[![Original typesetting on page 643, passage 5](../../scans/p0668/b005.png)](../../scans/p0668/b005.png)

Such a detailed investigation is motivated by the fact that for given con<img class="inline-scan" src="../scans/p0668/i007.png" alt="Original inline notation, page 643" width="458" height="73" style="width:5.496em;height:auto;vertical-align:-0.132em"> or as we say for a given "oscillatory system," we can think of the system as being acted on by periodic exciting forces of very different circular frequencies, and it is important to consider the solution of the differential equation for these widely different exciting forces. In order to describe the function conveniently we introduce the quantity <img class="inline-scan" src="../scans/p0668/i008.png" alt="Original printed text, page 643" width="662" height="106" style="width:7.944em;height:auto;vertical-align:-0.192em"> <img class="inline-scan" src="../scans/p0668/i009.png" alt="Original printed text, page 643" width="501" height="78" style="width:6.012em;height:auto;vertical-align:-0.180em"> <img class="inline-scan" src="../scans/p0668/i010.png" alt="Original printed text, page 643" width="422" height="63" style="width:5.064em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0668/i011.png" alt="Original printed text, page 643" width="753" height="86" style="width:9.036em;height:auto;vertical-align:-0.252em"> system would have for free oscillations if the friction <img class="inline-scan" src="../../scans/p0668/i012.png" alt="Original inline notation, page 643" width="32" height="42" style="width:0.384em;height:auto;vertical-align:-0.012em"> were zero; or,

<a id="page-669"></a>

## Page 644

[Original page](../../scans/p0669.png)

briefly, the *natural frequency of the undamped system* <img class="inline-scan" src="../scans/p0669/i001.png" alt="Original inline notation, page 644" width="578" height="85" style="width:7.225em;height:auto;vertical-align:-0.288em"> actual frequency of the free system, owing to the friction <img class="inline-scan" src="../../scans/p0669/i002.png" alt="Original inline notation, page 644" width="53" height="54" style="width:0.617em;height:auto;vertical-align:-0.140em"> is not equal <img class="inline-scan" src="../scans/p0669/i003.png" alt="Original printed text, page 644" width="717" height="78" style="width:8.353em;height:auto;vertical-align:-0.198em">

[![Original typesetting on page 644, passage 1](../../scans/p0669/b001.png)](../../scans/p0669/b001.png)

system has no frequency; it is aperiodic.)

The function <img class="inline-scan" src="../../scans/p0669/i004.png" alt="Original inline notation, page 644" width="162" height="84" style="width:1.887em;height:auto;vertical-align:-0.233em"> tends asymptotically to the value zero as the exciting frequency tends to infinity, and, in fact, it vanishes to the

[![Original typesetting on page 644, passage 2](../../scans/p0669/b002.png)](../../scans/p0669/b002.png)

force of frequency zero and magnitude one, that is, a constant force of magnitude one, gives rise to a displacement of the oscillatory system <img class="inline-scan" src="../scans/p0669/i005.png" alt="Original printed text, page 644" width="775" height="88" style="width:9.029em;height:auto;vertical-align:-0.291em"> <img class="inline-scan" src="../scans/p0669/i006.png" alt="Original printed text, page 644" width="465" height="84" style="width:5.417em;height:auto;vertical-align:-0.280em"> <img class="inline-scan" src="../scans/p0669/i007.png" alt="Original printed text, page 644" width="513" height="85" style="width:5.977em;height:auto;vertical-align:-0.291em"> <img class="inline-scan" src="../scans/p0669/i008.png" alt="Original printed text, page 644" width="661" height="65" style="width:7.701em;height:auto;vertical-align:-0.023em"> <img class="inline-scan" src="../../scans/p0669/i009.png" alt="Original inline notation, page 644" width="185" height="84" style="width:2.155em;height:auto;vertical-align:-0.245em"> cannot vanish except where the derivative of the expression

[![Original typesetting on page 644, passage 3](../../scans/p0669/b003.png)](../../scans/p0669/b003.png)

the equation

[![Original typesetting on page 644, passage 4](../../scans/p0669/b004.png)](../../scans/p0669/b004.png)

holds. In order that such a value may exist we must obviously have

[![Original typesetting on page 644, passage 5](../../scans/p0669/b005.png)](../../scans/p0669/b005.png)

Since the function <img class="inline-scan" src="../../scans/p0669/i010.png" alt="Original inline notation, page 644" width="160" height="85" style="width:1.864em;height:auto;vertical-align:-0.233em"> is positive everywhere, increases monotonically for small values of <img class="inline-scan" src="../../scans/p0669/i011.png" alt="Original inline notation, page 644" width="75" height="53" style="width:0.874em;height:auto;vertical-align:-0.163em"> and vanishes at infinity, this value <img class="inline-scan" src="../../scans/p0669/i012.png" alt="Original inline notation, page 644" width="82" height="57" style="width:0.955em;height:auto;vertical-align:-0.221em"> must give a maximum. We call this frequency <img class="inline-scan" src="../../scans/p0669/i013.png" alt="Original inline notation, page 644" width="83" height="56" style="width:0.967em;height:auto;vertical-align:-0.210em"> the "resonance frequency" of the system.

By substituting this expression for <img class="inline-scan" src="../../scans/p0669/i014.png" alt="Original inline notation, page 644" width="85" height="57" style="width:0.990em;height:auto;vertical-align:-0.198em"> we find that the value of the

[![Original typesetting on page 644, passage 6](../../scans/p0669/b006.png)](../../scans/p0669/b006.png)

<img class="inline-scan" src="../scans/p0669/i015.png" alt="Original inline notation, page 644" width="351" height="73" style="width:4.089em;height:auto;vertical-align:-0.163em"> this value increases beyond all bounds. For <img class="inline-scan" src="../../scans/p0669/i016.png" alt="Original inline notation, page 644" width="217" height="74" style="width:2.528em;height:auto;vertical-align:-0.163em"> that is, for an undamped oscillatory system, the function <img class="inline-scan" src="../../scans/p0669/i017.png" alt="Original inline notation, page 644" width="160" height="84" style="width:1.864em;height:auto;vertical-align:-0.233em"> has an infinite discontinuity at the value <img class="inline-scan" src="../../scans/p0669/i018.png" alt="Original inline notation, page 644" width="287" height="57" style="width:3.344em;height:auto;vertical-align:-0.175em"> This is a limiting case to which we shall give special consideration later.

The graph of the function <img class="inline-scan" src="../../scans/p0669/i019.png" alt="Original inline notation, page 644" width="160" height="84" style="width:1.864em;height:auto;vertical-align:-0.233em"> is called the *resonance curve* of the system. The fact that for <img class="inline-scan" src="../../scans/p0669/i020.png" alt="Original inline notation, page 644" width="268" height="57" style="width:3.122em;height:auto;vertical-align:-0.198em"> (and consequently for small values <img class="inline-scan" src="../scans/p0669/i021.png" alt="Original inline notation, page 644" width="140" height="62" style="width:1.631em;height:auto;vertical-align:-0.012em"> in the neighborhood of the natural frequency) the distortion of <img class="inline-scan" src="../scans/p0669/i022.png" alt="Original inline notation, page 644" width="782" height="88" style="width:9.111em;height:auto;vertical-align:-0.256em"> particularly large is the mathematical expression of the "phenomenon of resonance," which for fixed values of <img class="inline-scan" src="../scans/p0669/i023.png" alt="Original inline notation, page 644" width="292" height="63" style="width:3.402em;height:auto;vertical-align:0.012em"> is more and more evident as <img class="inline-scan" src="../../scans/p0669/i024.png" alt="Original inline notation, page 644" width="32" height="42" style="width:0.373em;height:auto;vertical-align:0.000em"> becomes smaller and smaller.

<a id="page-670"></a>

## Page 645

[Original page](../../scans/p0670.png)

[![Original typesetting on page 645, passage 1](../../scans/p0670/b001.png)](../../scans/p0670/b001.png)

different values of <img class="inline-scan" src="../../scans/p0670/i002.png" alt="Original inline notation, page 645" width="259" height="77" style="width:3.238em;height:auto;vertical-align:-0.200em"> We see that for small values of Dwell-marked <img class="inline-scan" src="../scans/p0670/i003.png" alt="Original printed text, page 645" width="556" height="42" style="width:6.950em;height:auto;vertical-align:-0.025em"> <img class="inline-scan" src="../scans/p0670/i004.png" alt="Original printed text, page 645" width="512" height="69" style="width:6.400em;height:auto;vertical-align:-0.138em"> <img class="inline-scan" src="../scans/p0670/i005.png" alt="Original printed text, page 645" width="957" height="80" style="width:11.963em;height:auto;vertical-align:-0.275em"> <img class="inline-scan" src="../scans/p0670/i006.png" alt="Original printed text, page 645" width="403" height="58" style="width:5.038em;height:auto;vertical-align:0.013em">

[![Original typesetting on page 645, passage 2, including Figure 9.3](../../scans/p0670/b002.png)](../../scans/p0670/b002.png)

the maxima move towards the left, and for the value <img class="inline-scan" src="../../scans/p0670/i007.png" alt="Original inline notation, page 645" width="351" height="88" style="width:4.388em;height:auto;vertical-align:-0.175em"> we have <img class="inline-scan" src="../scans/p0670/i008.png" alt="Original printed text, page 645" width="507" height="73" style="width:6.338em;height:auto;vertical-align:-0.188em"> <img class="inline-scan" src="../scans/p0670/i009.png" alt="Original printed text, page 645" width="583" height="79" style="width:7.288em;height:auto;vertical-align:-0.275em"> <img class="inline-scan" src="../scans/p0670/i010.png" alt="Original printed text, page 645" width="576" height="80" style="width:7.200em;height:auto;vertical-align:-0.288em"> <img class="inline-scan" src="../scans/p0670/i011.png" alt="Original printed text, page 645" width="405" height="58" style="width:5.063em;height:auto;vertical-align:-0.013em"> <img class="inline-scan" src="../scans/p0670/i012.png" alt="Original printed text, page 645" width="347" height="58" style="width:4.338em;height:auto;vertical-align:0.000em">

[![Original typesetting on page 645, passage 3](../../scans/p0670/b003.png)](../../scans/p0670/b003.png)

zero of <img class="inline-scan" src="../../scans/p0670/i013.png" alt="Original inline notation, page 645" width="193" height="70" style="width:2.413em;height:auto;vertical-align:-0.150em"> the resonance curve no longer has a maximum, and resonance no longer occurs.

In general, the resonance phenomenon ceases as soon as the condition

[![Original typesetting on page 645, passage 4](../../scans/p0670/b004.png)](../../scans/p0670/b004.png)

becomes true. In the case of the equality sign, the resonance curve

[![Original typesetting on page 645, passage 5](../../scans/p0670/b005.png)](../../scans/p0670/b005.png)

declines towards zero.

<a id="page-671"></a>

## Page 646

[Original page](../../scans/p0671.png)

<img class="inline-scan" src="../../scans/p0671/i001.png" alt="Original inline notation, page 646" width="60" height="62" style="width:0.699em;height:auto;vertical-align:-0.023em"> *Further Discussion of the Oscillation*

We cannot, however, remain content with the above discussion. To really understand the phenomenon of forced motion an additional point needs to be emphasized. The particular integral <img class="inline-scan" src="../scans/p0671/i002.png" alt="Original inline notation, page 646" width="506" height="73" style="width:6.012em;height:auto;vertical-align:-0.071em"> be regarded as a *limiting state* which the complete integral

[![Original typesetting on page 646, passage 1](../../scans/p0671/b001.png)](../../scans/p0671/b001.png)

approaches more and more closely *as time goes on,* since the free

[![Original typesetting on page 646, passage 2](../../scans/p0671/b002.png)](../../scans/p0671/b002.png)

with the passage of time. This fading away will take place slowly if <img class="inline-scan" src="../../scans/p0671/i003.png" alt="Original inline notation, page 646" width="33" height="41" style="width:0.392em;height:auto;vertical-align:-0.012em"> is small, rapidly if <img class="inline-scan" src="../../scans/p0671/i004.png" alt="Original inline notation, page 646" width="33" height="41" style="width:0.392em;height:auto;vertical-align:0.000em"> is large.

Let us suppose, for example, that at the beginning of the motion, that is, at time <img class="inline-scan" src="../../scans/p0671/i005.png" alt="Original inline notation, page 646" width="210" height="73" style="width:2.495em;height:auto;vertical-align:-0.143em"> the system is at rest, so that <img class="inline-scan" src="../scans/p0671/i006.png" alt="Original inline notation, page 646" width="481" height="80" style="width:5.715em;height:auto;vertical-align:-0.214em"> <img class="inline-scan" src="../scans/p0671/i007.png" alt="Original printed text, page 646" width="577" height="81" style="width:6.855em;height:auto;vertical-align:-0.238em"> <img class="inline-scan" src="../scans/p0671/i008.png" alt="Original printed text, page 646" width="769" height="64" style="width:9.137em;height:auto;vertical-align:-0.036em"> <img class="inline-scan" src="../scans/p0671/i009.png" alt="Original printed text, page 646" width="1102" height="81" style="width:13.093em;height:auto;vertical-align:-0.238em"> see at once that they are <img class="inline-scan" src="../scans/p0671/i010.png" alt="Original inline notation, page 646" width="108" height="51" style="width:1.283em;height:auto;vertical-align:-0.036em"> both zero. Even when the exciting frequency is approximately or exactly equal to <img class="inline-scan" src="../../scans/p0671/i011.png" alt="Original inline notation, page 646" width="103" height="56" style="width:1.224em;height:auto;vertical-align:-0.190em"> so that resonance <img class="inline-scan" src="../scans/p0671/i012.png" alt="Original printed text, page 646" width="719" height="85" style="width:8.543em;height:auto;vertical-align:-0.261em"> <img class="inline-scan" src="../../scans/p0671/i013.png" alt="Original printed text, page 646" width="1082" height="88" style="width:12.855em;height:auto;vertical-align:-0.273em"> <img class="inline-scan" src="../scans/p0671/i014.png" alt="Original printed text, page 646" width="646" height="84" style="width:7.675em;height:auto;vertical-align:-0.273em">

[![Original typesetting on page 646, passage 3](../../scans/p0671/b003.png)](../../scans/p0671/b003.png)

first make its appearance when this function fades away; that is, it will appear more slowly as <img class="inline-scan" src="../../scans/p0671/i015.png" alt="Original inline notation, page 646" width="32" height="40" style="width:0.380em;height:auto;vertical-align:0.000em"> grows smaller.

For the undamped system, that is, for <img class="inline-scan" src="../../scans/p0671/i016.png" alt="Original inline notation, page 646" width="218" height="73" style="width:2.590em;height:auto;vertical-align:-0.154em"> our solution fails when the exciting frequency is equal to the natural circular frequency <img class="inline-scan" src="../../scans/p0671/i017.png" alt="Original inline notation, page 646" width="431" height="109" style="width:5.121em;height:auto;vertical-align:-0.226em"> for then <img class="inline-scan" src="../../scans/p0671/i018.png" alt="Original inline notation, page 646" width="186" height="85" style="width:2.210em;height:auto;vertical-align:-0.214em"> is infinite. We therefore cannot obtain a

[![Original typesetting on page 646, passage 4](../../scans/p0671/b004.png)](../../scans/p0671/b004.png)

If we substitute this expression in the differential equation, remembering that

[![Original typesetting on page 646, passage 5](../../scans/p0671/b005.png)](../../scans/p0671/b005.png)

we have

[![Original typesetting on page 646, passage 6](../../scans/p0671/b006.png)](../../scans/p0671/b006.png)

Thus *when resonance occurs in an undamped system we have* <img class="inline-scan" src="../scans/p0671/i019.png" alt="Original inline notation, page 646" width="340" height="64" style="width:4.206em;height:auto;vertical-align:-0.012em">

[![Original typesetting on page 646, passage 7](../../scans/p0671/b007.png)](../../scans/p0671/b007.png)

<a id="page-672"></a>

## Page 647

[Original page](../../scans/p0672.png)

<img class="inline-scan" src="../scans/p0672/i001.png" alt="Original printed text, page 647" width="1136" height="92" style="width:13.632em;height:auto;vertical-align:-0.336em">

[![Original typesetting on page 647, passage 1](../../scans/p0672/b001.png)](../../scans/p0672/b001.png)

We thus see that we have found a function which may be referred to as an oscillation, but whose amplitude increases proportionally with the time. The superposed free oscillation does not fade away since it is undamped; but it retains its original amplitude and becomes unimportant in comparison with the increasing amplitude of the special forced oscillation. The fact that in this case the solution oscillates backward and forward between positive and negative bounds which continually increase as time goes on represents the real meaning of the infinite discontinuity of the resonance function for an undamped

[![Original typesetting on page 647, passage 2](../../scans/p0672/b002.png)](../../scans/p0672/b002.png)

<img class="inline-scan" src="../scans/p0672/i002.png" alt="Original inline notation, page 647" width="57" height="42" style="width:0.677em;height:auto;vertical-align:0.000em"> *Remarks on the Construction of Recording Instruments*

In a great variety of applications in physics and engineering the discussion in the previous subsection is of the utmost importance. With many instruments, such as galvanometers, seismographs, oscillatory electrical circuits in radio receivers, and microphone diaphragms, the problem is to record an oscillatory displacement <img class="inline-scan" src="../../scans/p0672/i003.png" alt="Original inline notation, page 647" width="41" height="35" style="width:0.492em;height:auto;vertical-align:0.048em"> due to an external periodic force. In such cases the quantity <img class="inline-scan" src="../../scans/p0672/i004.png" alt="Original inline notation, page 647" width="41" height="35" style="width:0.492em;height:auto;vertical-align:0.024em"> satisfies our differential equation, at least to a first

[![Original typesetting on page 647, passage 3](../../scans/p0672/b003.png)](../../scans/p0672/b003.png)

expand the force in a Fourier series of the form

[![Original typesetting on page 647, passage 4](../../scans/p0672/b004.png)](../../scans/p0672/b004.png)

or, better still, we can think of it as represented with sufficient accuracy by

[![Original typesetting on page 647, passage 5](../../scans/p0672/b005.png)](../../scans/p0672/b005.png)

only. By the principle of superposition <img class="inline-scan" src="../../scans/p0672/i005.png" alt="Original inline notation, page 647" width="279" height="79" style="width:3.348em;height:auto;vertical-align:-0.288em"> the solution <img class="inline-scan" src="../../scans/p0672/i006.png" alt="Original inline notation, page 647" width="115" height="71" style="width:1.380em;height:auto;vertical-align:-0.180em"> of the differential equation, apart from the superposed free oscillation, will be

[![Original typesetting on page 647, passage 6](../../scans/p0672/b006.png)](../../scans/p0672/b006.png)

or approximately by a finite expression of the form

[![Original typesetting on page 647, passage 7](../../scans/p0672/b007.png)](../../scans/p0672/b007.png)

<img class="inline-scan" src="../../scans/p0672/i007.png" alt="Original inline notation, page 647" width="21" height="30" style="width:0.293em;height:auto;vertical-align:0.335em"> Questions of convergence will not be discussed here.

<a id="page-673"></a>

## Page 648

[Original page](../../scans/p0673.png)

By virtue of our previous results

[![Original typesetting on page 648, passage 1](../../scans/p0673/b001.png)](../../scans/p0673/b001.png)

We can then describe the action of an arbitrary periodic external force in the following way: if we resolve the exciting force into purely periodic components, the individual terms of the Fourier series, then each component is subject to its own distortion of amplitude and phase displacement, and the separate effects are then superposed additively. If we are interested only in the distortion of amplitude (the phase displacement is only of secondary <img class="inline-scan" src="../../scans/p0673/i001.png" alt="Original inline notation, page 648" width="394" height="83" style="width:5.030em;height:auto;vertical-align:-0.294em"> in applications and, moreover, can be discussed in the same way as the distortion of amplitude), a study of the resonance curve gives us complete information about the way in which the motions of the

[![Original typesetting on page 648, passage 2](../scans/p0673/b002.png)](../scans/p0673/b002.png)

values of <img class="inline-scan" src="../scans/p0673/i002.png" alt="Original inline notation, page 648" width="550" height="73" style="width:7.021em;height:auto;vertical-align:-0.191em"> the effect of the exciting frequency on the displace<img class="inline-scan" src="../scans/p0673/i003.png" alt="Original inline notation, page 648" width="223" height="50" style="width:2.847em;height:auto;vertical-align:-0.026em"> will be hardly perceptible. On the other hand, all exciting frequencies in the neighborhood of <img class="inline-scan" src="../../scans/p0673/i004.png" alt="Original inline notation, page 648" width="96" height="54" style="width:1.226em;height:auto;vertical-align:-0.217em"> the (circular) resonance frequency, will markedly <img class="inline-scan" src="../scans/p0673/i005.png" alt="Original printed text, page 648" width="681" height="79" style="width:8.694em;height:auto;vertical-align:-0.306em">

In the construction of physical measuring and recording apparatus the <img class="inline-scan" src="../scans/p0673/i006.png" alt="Original inline notation, page 648" width="705" height="68" style="width:9.000em;height:auto;vertical-align:-0.166em"> are at our disposal, at least within wide limits. These should be chosen so that the shape of the resonance curve is as well adapted as possible to the special requirements of the measurement in question. Here two considerations predominate. First, it is desirable that the apparatus should be as sensitive as <img class="inline-scan" src="../scans/p0673/i007.png" alt="Original inline notation, page 648" width="287" height="78" style="width:3.664em;height:auto;vertical-align:-0.306em"> that is, for all frequencies <img class="inline-scan" src="../../scans/p0673/i008.png" alt="Original inline notation, page 648" width="48" height="35" style="width:0.613em;height:auto;vertical-align:0.013em"> in question the value of <img class="inline-scan" src="../../scans/p0673/i009.png" alt="Original inline notation, page 648" width="37" height="33" style="width:0.472em;height:auto;vertical-align:0.038em"> should be as large as possible. For small values of <img class="inline-scan" src="../scans/p0673/i010.png" alt="Original inline notation, page 648" width="281" height="51" style="width:3.587em;height:auto;vertical-align:-0.140em"> have seen, <img class="inline-scan" src="../../scans/p0673/i011.png" alt="Original inline notation, page 648" width="37" height="33" style="width:0.472em;height:auto;vertical-align:0.051em"> is approximately proportional to <img class="inline-scan" src="../../scans/p0673/i012.png" alt="Original inline notation, page 648" width="116" height="73" style="width:1.481em;height:auto;vertical-align:-0.179em"> so that the number <img class="inline-scan" src="../../scans/p0673/i013.png" alt="Original inline notation, page 648" width="98" height="73" style="width:1.251em;height:auto;vertical-align:-0.166em"> is a measure of the sensitiveness of the instrument for small exciting frequencies. The sensitiveness can therefore be increased by increasing <img class="inline-scan" src="../../scans/p0673/i014.png" alt="Original inline notation, page 648" width="116" height="73" style="width:1.481em;height:auto;vertical-align:-0.179em"> that is, by weakening the restoring force.

[![Original typesetting on page 648, passage 3](../../scans/p0673/b003.png)](../../scans/p0673/b003.png)

adequate approximation to the exciting force. We then say that the apparatus records the exciting force <img class="inline-scan" src="../../scans/p0673/i016.png" alt="Original inline notation, page 648" width="130" height="79" style="width:1.660em;height:auto;vertical-align:-0.281em"> with relative freedom from distortion if for all circular frequencies <img class="inline-scan" src="../../scans/p0673/i017.png" alt="Original inline notation, page 648" width="447" height="78" style="width:5.706em;height:auto;vertical-align:-0.243em"> the distortion factor has approximately the same value. This condition is indispensable if we wish to derive conclusions about the exciting process directly from the behavior of the apparatus; if, for example, a recorder or radio is to reproduce both high and low musical notes with an approximately correct ratio of intensity. The requirement that the reproduction should be relatively "distortionless" can

[![Original typesetting on page 648, passage 4](../../scans/p0673/b004.png)](../../scans/p0673/b004.png)

<img class="inline-scan" src="../../scans/p0673/i018.png" alt="Original inline notation, page 648" width="21" height="29" style="width:0.290em;height:auto;vertical-align:0.331em"> Since, for example, it is imperceptible to the human <img class="inline-scan" src="../../scans/p0673/i019.png" alt="Original inline notation, page 648" width="110" height="39" style="width:1.517em;height:auto;vertical-align:0.000em">

<a id="page-674"></a>

## Page 649

[Original page](../../scans/p0674.png)

[![Original typesetting on page 649, passage 1](../../scans/p0674/b001.png)](../../scans/p0674/b001.png)

never be satisfied exactly, since no portion of the resonance curve is exactly horizontal. We can, however, attempt to choose the constants <img class="inline-scan" src="../scans/p0674/i001.png" alt="Original inline notation, page 649" width="363" height="69" style="width:4.684em;height:auto;vertical-align:-0.129em"> the apparatus in such a way that no marked resonance occurs, and also in such a way that the curve has a horizontal tangent at the beginning, so that <img class="inline-scan" src="../../scans/p0674/i002.png" alt="Original inline notation, page 649" width="305" height="70" style="width:3.935em;height:auto;vertical-align:-0.219em"> remains approximately constant for small values of <img class="inline-scan" src="../../scans/p0674/i003.png" alt="Original inline notation, page 649" width="68" height="39" style="width:0.877em;height:auto;vertical-align:-0.013em"> As we have learned above, we can do this by putting

[![Original typesetting on page 649, passage 2](../../scans/p0674/b002.png)](../../scans/p0674/b002.png)

Given a constant <img class="inline-scan" src="../../scans/p0674/i004.png" alt="Original inline notation, page 649" width="57" height="38" style="width:0.735em;height:auto;vertical-align:-0.026em"> and a constant <img class="inline-scan" src="../../scans/p0674/i005.png" alt="Original inline notation, page 649" width="60" height="68" style="width:0.774em;height:auto;vertical-align:-0.155em"> we can satisfy this requirement by adjusting the friction <img class="inline-scan" src="../../scans/p0674/i006.png" alt="Original inline notation, page 649" width="30" height="37" style="width:0.387em;height:auto;vertical-align:0.000em"> properly, for example, by inserting a properly chosen resistance in an electrical circuit. The resonance curve then shows <img class="inline-scan" src="../scans/p0674/i007.png" alt="Original inline notation, page 649" width="234" height="58" style="width:3.019em;height:auto;vertical-align:0.000em"> from the frequency <img class="inline-scan" src="../../scans/p0674/i008.png" alt="Original inline notation, page 649" width="39" height="56" style="width:0.503em;height:auto;vertical-align:-0.039em"> to circular frequencies near the natural circular fre<img class="inline-scan" src="../scans/p0674/i009.png" alt="Original inline notation, page 649" width="342" height="64" style="width:4.413em;height:auto;vertical-align:-0.348em"> of the undamped system the instrument is nearly distortionless, and that above this frequency the damping is considerable. We therefore obtain relative freedom from distortion in a given interval of frequencies by first choosing <img class="inline-scan" src="../../scans/p0674/i010.png" alt="Original inline notation, page 649" width="58" height="39" style="width:0.748em;height:auto;vertical-align:-0.039em"> so small and <img class="inline-scan" src="../../scans/p0674/i011.png" alt="Original inline notation, page 649" width="40" height="57" style="width:0.516em;height:auto;vertical-align:-0.013em"> so large that the natural circular frequency <img class="inline-scan" src="../../scans/p0674/i012.png" alt="Original inline notation, page 649" width="76" height="55" style="width:0.981em;height:auto;vertical-align:-0.245em"> of the undamped system is greater than any of the exciting circular frequencies under consideration, and then choosing a damping factor <img class="inline-scan" src="../scans/p0674/i013.png" alt="Original inline notation, page 649" width="123" height="57" style="width:1.587em;height:auto;vertical-align:0.000em"> <img class="inline-scan" src="../scans/p0674/i014.png" alt="Original printed text, page 649" width="534" height="58" style="width:6.890em;height:auto;vertical-align:-0.065em"> <img class="inline-scan" src="../scans/p0674/i015.png" alt="Original printed text, page 649" width="916" height="84" style="width:11.819em;height:auto;vertical-align:-0.323em">
