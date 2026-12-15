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

The simplest type of mechanical vibration has already been considered in Chapter <img class="inline-scan" src="../../scans/p0659/i002.png" alt="Original inline notation, page 634" width="346" height="86" style="width:4.111em;height:auto;vertical-align:-0.273em"> We there considered a particle of mass <img class="inline-scan" src="../../scans/p0659/i003.png" alt="Original inline notation, page 634" width="64" height="42" style="width:0.760em;height:auto;vertical-align:-0.036em"> which is free to move on the <img class="inline-scan" src="../scans/p0659/i004.png" alt="Original inline notation, page 634" width="203" height="62" style="width:2.412em;height:auto;vertical-align:-0.012em"> and which is brought back to its initial position <img class="inline-scan" src="../../scans/p0659/i005.png" alt="Original inline notation, page 634" width="208" height="61" style="width:2.471em;height:auto;vertical-align:0.000em"> by a restoring force. The magnitude of this restoring force we took to be proportional to the displacement <i>x</i> by, in fact, equating it to <img class="inline-scan" src="../scans/reflow-inline/p0659/i007-1.png" alt="Original inline notation, page 634" width="177" height="73" style="width:2.103em;height:auto;vertical-align:-0.154em"> where <i>k</i> is a positive constant and the negative sign expresses the fact that the force is always directed toward the origin. We shall now assume that there is a frictional force present also and that this frictional force is proportional to the velocity <img class="inline-scan" src="../scans/reflow-inline/p0659/i008-1.png" alt="Original printed text, page 634" width="344" height="84" style="width:4.087em;height:auto;vertical-align:-0.214em"> of the particle and opposed to it. This force is then given by an expression of the form <img class="inline-scan" src="../../scans/p0659/i013.png" alt="Original inline notation, page 634" width="164" height="69" style="width:1.949em;height:auto;vertical-align:-0.166em"> with a positive frictional constant <img class="inline-scan" src="../../scans/p0659/i014.png" alt="Original inline notation, page 634" width="50" height="42" style="width:0.594em;height:auto;vertical-align:-0.048em"> Finally, we shall assume that the particle is also acted on by an external force which is a <img class="inline-scan" src="../../scans/p0659/i015.png" alt="Original inline notation, page 634" width="436" height="86" style="width:5.180em;height:auto;vertical-align:-0.273em"> of the time <img class="inline-scan" src="../../scans/p0659/i016.png" alt="Original inline notation, page 634" width="43" height="51" style="width:0.511em;height:auto;vertical-align:-0.012em"> Then by Newton's fundamental law the product of the mass <img class="inline-scan" src="../../scans/p0659/i017.png" alt="Original inline notation, page 634" width="62" height="42" style="width:0.737em;height:auto;vertical-align:0.000em"> and the acceleration <img class="inline-scan" src="../../scans/p0659/i018.png" alt="Original inline notation, page 634" width="42" height="53" style="width:0.499em;height:auto;vertical-align:0.012em"> must be equal to the total force, that is, the elastic force plus the frictional force plus the external force. This is expressed by the equation

[![Original typesetting on page 634, passage 1](../../scans/p0659/b001.png)](../../scans/p0659/b001.png)

This equation governs the motion of the particle. If we recall the previous examples of differential equations, such as the integration problem for <img class="inline-scan" src="../scans/reflow-bands/p0659/b002-0.png" alt="Printed notation, page 634" width="625" height="91" style="width:7.426em;height:auto;vertical-align:-0.266em"> solved by <img class="inline-scan" src="../scans/reflow-bands/p0659/b002-1.png" alt="Printed notation, page 634" width="658" height="91" style="width:7.818em;height:auto;vertical-align:-0.254em"> or the solution of the particular differential equation <img class="inline-scan" src="../scans/reflow-bands/p0659/b002-2.png" alt="Printed notation, page 634" width="859" height="86" style="width:10.206em;height:auto;vertical-align:-0.278em"> we observe that these problems have an infinite number of distinct solutions. Here too we shall find that there are an infinite number of solutions, a fact expressed in the following way. It is possible to find a *general solution* or *complete integral* <img class="inline-scan" src="../scans/p0659/i019.png" alt="Original inline notation, page 634" width="125" height="79" style="width:1.471em;height:auto;vertical-align:-0.212em"> of the differential equation, depending not only <img class="inline-scan" src="../scans/p0659/i020.png" alt="Original inline notation, page 634" width="100" height="43" style="width:1.188em;height:auto;vertical-align:-0.024em"> the independent variable <img class="inline-scan" src="../scans/p0659/i021.png" alt="Original inline notation, page 634" width="24" height="51" style="width:0.285em;height:auto;vertical-align:-0.012em"> but also on two arbitrary parameters <img class="inline-scan" src="../scans/reflow-inline/p0659/i022-1.png" alt="Original inline notation, page 634" width="61" height="77" style="width:0.725em;height:auto;vertical-align:-0.202em"> and <img class="inline-scan" src="../scans/reflow-inline/p0659/i022-3.png" alt="Original inline notation, page 634" width="82" height="77" style="width:0.974em;height:auto;vertical-align:-0.202em"> called the *constants of integration.* Assigning special values to these constants we obtain a particular solution, and *every* solution can be found by assigning special values to these constants.

This fact is quite understandable <img class="inline-scan" src="../scans/reflow-inline/p0659/i023-1.png" alt="Original inline notation, page 634" width="101" height="81" style="width:1.200em;height:auto;vertical-align:-0.261em"> also <img class="inline-scan" src="../scans/reflow-inline/p0659/i023-3.png" alt="Original inline notation, page 634" width="261" height="81" style="width:3.101em;height:auto;vertical-align:-0.261em"> We cannot expect that the differential equation alone <img class="inline-scan" src="../scans/p0659/i024.png" alt="Original inline notation, page 634" width="118" height="57" style="width:1.402em;height:auto;vertical-align:-0.012em"> determine the motion completely. On the contrary, it is plausible that at a given instant, say at the time <img class="inline-scan" src="../../scans/p0659/i025.png" alt="Original inline notation, page 634" width="194" height="67" style="width:2.305em;height:auto;vertical-align:-0.143em"> we should be able to choose the initial position <img class="inline-scan" src="../../scans/p0659/i026.png" alt="Original inline notation, page 634" width="306" height="74" style="width:3.636em;height:auto;vertical-align:-0.178em"> and the initial velocity <img class="inline-scan" src="../../scans/p0659/i027.png" alt="Original inline notation, page 634" width="308" height="76" style="width:3.659em;height:auto;vertical-align:-0.214em"> (in short, the *initial state)* arbitrarily; in other words, at time <img class="inline-scan" src="../../scans/p0659/i028.png" alt="Original inline notation, page 634" width="177" height="58" style="width:2.103em;height:auto;vertical-align:-0.012em"> we should be able to start the particle from any initial position with any velocity. This being done, we may expect the rest of the

<a id="page-660"></a>

## Page 635

[Original page](../../scans/p0660.png)

motion to be completely determined. The two arbitrary constants <img class="inline-scan" src="../scans/reflow-inline/p0660/i001-1.png" alt="Original inline notation, page 635" width="57" height="73" style="width:0.664em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0660/i001-3.png" alt="Original inline notation, page 635" width="58" height="73" style="width:0.676em;height:auto;vertical-align:-0.198em"> in the general solution are just enough to enable us to select the particular solution which fits these initial conditions. In the next section we shall see that this can be done in one way only.

If no external force is present, that is, if <img class="inline-scan" src="../../scans/p0660/i002.png" alt="Original inline notation, page 635" width="327" height="84" style="width:3.810em;height:auto;vertical-align:-0.245em"> the motion is called a *free motion.* The differential equation is then said to be <i>homogeneous.</i> <img class="inline-scan" src="../scans/reflow-inline/p0660/i003-2.png" alt="Original inline notation, page 635" width="205" height="85" style="width:2.388em;height:auto;vertical-align:-0.291em"> is not equal to zero for all values of <img class="inline-scan" src="../../scans/p0660/i004.png" alt="Original inline notation, page 635" width="44" height="64" style="width:0.513em;height:auto;vertical-align:-0.163em"> we say that the motion is *forced* and that the differential equation is *nonhomogeneous.* The term <img class="inline-scan" src="../../scans/p0660/i005.png" alt="Original inline notation, page 635" width="141" height="84" style="width:1.643em;height:auto;vertical-align:-0.268em"> is also occasionally referred to as the <i>per-</i>

*turbation term.*

[![Original typesetting on page 635, passage 1](../../scans/p0660/b001.png)](../../scans/p0660/b001.png)

A mechanical system of the simple type described can physically be realized only approximately. An example is offered by the pendulum, provided its oscillations are small. The oscillations of a magnetic needle, the oscillations of the centre of a telephone or microphone diaphragm, and other mechanical vibrations can be represented to within a certain degree of accuracy by systems such as described. But there is another type of phenomenon which corresponds with great precision to our differential equation (1). This is the oscillatory electrical circuit.

We consider the circuit sketched in Fig. 9.1, having inductance μ, resistance ρ, and capacity *C* = 1/κ. We also suppose that the circuit is acted on by an external electromotive force <img class="inline-scan" src="../../scans/p0660/i007.png" alt="Original inline notation, page 635" width="130" height="85" style="width:1.515em;height:auto;vertical-align:-0.233em"> which is known as a function of the time <img class="inline-scan" src="../../scans/p0660/i008.png" alt="Original inline notation, page 635" width="44" height="62" style="width:0.513em;height:auto;vertical-align:-0.151em"> such as the voltage supplied by a dynamo or the voltage due to electric waves. In order to describe the process taking place in the circuit we denote the voltage across the condenser by <i>E</i> and the charge in the condenser by <img class="inline-scan" src="../../scans/p0660/i010.png" alt="Original inline notation, page 635" width="77" height="76" style="width:0.897em;height:auto;vertical-align:-0.198em"> These quantities are then connected

[![Figure 9.1](../scans/reflow-figures/0660-002-01.png)](../scans/reflow-figures/0660-002-01.png)

**Figure 9.1** Oscillatory electrical circuit.

by the equation <img class="inline-scan" src="../scans/reflow-bands/p0660/b003-0.png" alt="Printed notation, page 635" width="573" height="86" style="width:6.676em;height:auto;vertical-align:-0.238em"> The current <img class="inline-scan" src="../scans/reflow-bands/p0660/b003-1.png" alt="Printed notation, page 635" width="52" height="72" style="width:0.606em;height:auto;vertical-align:-0.145em"> which like the voltage <img class="inline-scan" src="../../scans/p0660/i011.png" alt="Original inline notation, page 635" width="59" height="59" style="width:0.687em;height:auto;vertical-align:-0.012em"> is a function of the time, is defined as the rate of change of the charge per unit time, that is, as the rate at which the charge on the condenser diminishes: <img class="inline-scan" src="../scans/reflow-bands/p0660/b004-0.png" alt="Printed notation, page 635" width="1070" height="91" style="width:12.466em;height:auto;vertical-align:-0.214em"> Ohm's law states that the product of the current and the resistance is equal to the electromotive force (voltage); that is, it is equal to the condenser voltage <img class="inline-scan" src="../../scans/p0660/i012.png" alt="Original inline notation, page 635" width="59" height="59" style="width:0.687em;height:auto;vertical-align:0.012em"> minus the counter electromotive force due to self-induction plus the external electromotive force <img class="inline-scan" src="../scans/reflow-bands/p0660/b005-0.png" alt="Printed notation, page 635" width="150" height="86" style="width:1.748em;height:auto;vertical-align:-0.248em"> We thus arrive at the equation <img class="inline-scan" src="../scans/reflow-bands/p0660/b005-1.png" alt="Printed notation, page 635" width="541" height="93" style="width:6.303em;height:auto;vertical-align:-0.237em">

[![Original typesetting, page 635](../scans/reflow-bands/p0660/b005-2.png)](../scans/reflow-bands/p0660/b005-2.png)

<img class="inline-scan" src="../../scans/p0660/i013.png" alt="Original inline notation, page 635" width="269" height="85" style="width:3.134em;height:auto;vertical-align:-0.221em"> which is satisfied by the voltage in the circuit. We see therefore

<a id="page-661"></a>

## Page 636

[Original page](../../scans/p0661.png)

that we have obtained a differential equation of exactly type <img class="inline-scan" src="../../scans/p0661/i001.png" alt="Original inline notation, page 636" width="115" height="80" style="width:1.340em;height:auto;vertical-align:-0.210em"> Instead of the mass we have the inductance, instead of the frictional force, the resistance, and instead of the elastic constant, the reciprocal of the capacity, whereas the external electromotive force (apart from a constant factor) corresponds to the external force. If the electromotive force is zero, the differential equation is homogeneous.

If we multiply both sides of the differential equation by <img class="inline-scan" src="../scans/reflow-inline/p0661/i002-1.png" alt="Original inline notation, page 636" width="185" height="84" style="width:2.155em;height:auto;vertical-align:-0.210em"> and differentiate with respect to the time, we obtain for the current <img class="inline-scan" src="../scans/reflow-inline/p0661/i006-2.png" alt="Original printed text, page 636" width="41" height="64" style="width:0.478em;height:auto;vertical-align:-0.023em"> the corresponding equation

[![Original typesetting on page 636, passage 1](../../scans/p0661/b001.png)](../../scans/p0661/b001.png)

which differs from the equation for the voltage on the right-hand side only, and for free oscillations <img class="inline-scan" src="../../scans/p0661/i007.png" alt="Original inline notation, page 636" width="268" height="84" style="width:3.122em;height:auto;vertical-align:-0.221em"> has identically the same form.

### 9.2 Solution of the Homogeneous Equation. Free Oscillations {#chapter-09-s2}

[![Original typesetting on page 636, passage 2](../../scans/p0661/b002.png)](../../scans/p0661/b002.png)

<i>a</i>. <i>The Formal Solution</i>

We can easily obtain a solution of the homogeneous equation <img class="inline-scan" src="../../scans/p0661/i009.png" alt="Original inline notation, page 636" width="93" height="81" style="width:1.083em;height:auto;vertical-align:-0.210em"> <img class="inline-scan" src="../scans/reflow-bands/p0661/b003-0.png" alt="Printed notation, page 636" width="684" height="73" style="width:7.969em;height:auto;vertical-align:-0.145em"> in the form of an exponential expression, by determining a constant <img class="inline-scan" src="../scans/reflow-bands/p0661/b003-1.png" alt="Printed notation, page 636" width="42" height="66" style="width:0.489em;height:auto;vertical-align:-0.016em"> in such a way that the expression <img class="inline-scan" src="../scans/reflow-bands/p0661/b003-2.png" alt="Printed notation, page 636" width="265" height="69" style="width:3.087em;height:auto;vertical-align:-0.040em"> is a solution. If we substitute this tentative solution and its derivatives <i>ẋ</i> = <i>λe</i><sup><i>λt</i></sup>, <i>ẍ</i> = <i>λ</i>²<i>e</i><sup><i>λt</i></sup> in the differential equation and remove the common factor <img class="inline-scan" src="../scans/reflow-inline/p0661/i016-2.png" alt="Original inline notation, page 636" width="111" height="79" style="width:1.293em;height:auto;vertical-align:-0.175em"> we obtain the quadratic equation.

[![Original typesetting on page 636, passage 4](../../scans/p0661/b004.png)](../../scans/p0661/b004.png)

for <img class="inline-scan" src="../scans/reflow-inline/p0661/i017-2.png" alt="Original inline notation, page 636" width="56" height="65" style="width:0.653em;height:auto;vertical-align:-0.047em"> The roots of this equation are

[![Original typesetting, page 636](../scans/reflow-bands/p0661/b005-0.png)](../scans/reflow-bands/p0661/b005-0.png)

Each of the two expressions <img class="inline-scan" src="../scans/reflow-bands/p0661/b005-1.png" alt="Printed notation, page 636" width="758" height="68" style="width:8.831em;height:auto;vertical-align:-0.050em"> is, at least formally, a particular solution of the differential equation, as we see by carrying out the calculations in the reverse direction. Three different cases can now occur:

[![Original typesetting on page 636, passage 6](../../scans/p0661/b006.png)](../../scans/p0661/b006.png)

and unequal, and we have two solutions of the differential equation,

[![Original typesetting on page 636, passage 7](../../scans/p0661/b007.png)](../../scans/p0661/b007.png)

With the help of these two solutions we can at once construct a solution in which two arbitrary constants are present. For after differentiation we see that

[![Original typesetting on page 636, passage 8](../../scans/p0661/b008.png)](../../scans/p0661/b008.png)

<a id="page-662"></a>

## Page 637

[Original page](../../scans/p0662.png)

is also a solution of the differential equation. In Section <img class="inline-scan" src="../../scans/p0662/i001.png" alt="Original inline notation, page 637" width="99" height="61" style="width:1.153em;height:auto;vertical-align:-0.012em"> we shall show that this expression is in fact the most general solution of the equation; that is, that we can obtain <i>every</i> solution of the equation by substituting suitable numerical values for <img class="inline-scan" src="../scans/reflow-inline/p0662/i003-1.png" alt="Original inline notation, page 637" width="61" height="77" style="width:0.711em;height:auto;vertical-align:-0.186em"> and <img class="inline-scan" src="../scans/reflow-inline/p0662/i003-3.png" alt="Original inline notation, page 637" width="80" height="77" style="width:0.932em;height:auto;vertical-align:-0.186em">

[![Original typesetting on page 637, passage 1](../../scans/p0662/b001.png)](../../scans/p0662/b001.png)

to begin with we have, apart from a constant factor, only the one solution <img class="inline-scan" src="../scans/reflow-bands/p0662/b002-0.png" alt="Printed notation, page 637" width="623" height="83" style="width:7.258em;height:auto;vertical-align:-0.225em"> But we easily verify that in this case the function

[![Original typesetting, page 637](../scans/reflow-bands/p0662/b003-0.png)](../scans/reflow-bands/p0662/b003-0.png)

is also a solution of the differential <img class="inline-scan" src="../scans/reflow-bands/p0662/b003-1.png" alt="Printed notation, page 637" width="356" height="85" style="width:4.148em;height:auto;vertical-align:-0.272em"> For we find that

[![Original typesetting, page 637](../scans/reflow-bands/p0662/b003-2.png)](../scans/reflow-bands/p0662/b003-2.png)

and by substitution we see that the differential equation

[![Original typesetting on page 637, passage 4](../../scans/p0662/b004.png)](../../scans/p0662/b004.png)

is satisfied. Then the expression

[![Original typesetting on page 637, passage 5](../../scans/p0662/b005.png)](../../scans/p0662/b005.png)

again gives us a solution of the differential equation with two arbitrary constants of integration <img class="inline-scan" src="../scans/reflow-inline/p0662/i004-1.png" alt="Original inline notation, page 637" width="62" height="78" style="width:0.722em;height:auto;vertical-align:-0.198em"> and <img class="inline-scan" src="../scans/reflow-inline/p0662/i004-3.png" alt="Original inline notation, page 637" width="79" height="78" style="width:0.920em;height:auto;vertical-align:-0.198em">

[![Original typesetting on page 637, passage 6](../../scans/p0662/b006.png)](../../scans/p0662/b006.png)

solutions of the differential equation in complex form, given by the

[![Original typesetting on page 637, passage 7](../../scans/p0662/b007.png)](../../scans/p0662/b007.png)

formula

[![Original typesetting on page 637, passage 8](../../scans/p0662/b008.png)](../../scans/p0662/b008.png)

gives us for the real and imaginary parts of the complex solution <img class="inline-scan" src="../scans/p0662/i005.png" alt="Original inline notation, page 637" width="203" height="59" style="width:2.365em;height:auto;vertical-align:-0.198em"> the one hand the expressions

[![Original typesetting on page 637, passage 9](../../scans/p0662/b009.png)](../../scans/p0662/b009.png)

and on the other hand, the representation

[![Original typesetting on page 637, passage 10](../../scans/p0662/b010.png)](../../scans/p0662/b010.png)

From the second form of representation we see that <img class="inline-scan" src="../scans/reflow-inline/p0662/i006-1.png" alt="Original inline notation, page 637" width="62" height="78" style="width:0.722em;height:auto;vertical-align:-0.186em"> and <img class="inline-scan" src="../scans/reflow-inline/p0662/i006-3.png" alt="Original inline notation, page 637" width="62" height="78" style="width:0.722em;height:auto;vertical-align:-0.186em"> are (real) solutions of the differential equation. To verify this directly by differentiation and substitution is a simple exercise.

[![Original typesetting on page 637, passage 11](../../scans/p0662/b011.png)](../../scans/p0662/b011.png)

<a id="page-663"></a>

## Page 638

[Original page](../../scans/p0663.png)

From our two particular solutions we can again form a general solution

[![Original typesetting on page 638, passage 2](../../scans/p0663/b002.png)](../../scans/p0663/b002.png)

with two arbitrary constants <img class="inline-scan" src="../scans/reflow-inline/p0663/i001-1.png" alt="Original inline notation, page 638" width="61" height="78" style="width:0.747em;height:auto;vertical-align:-0.220em"> and <img class="inline-scan" src="../scans/reflow-inline/p0663/i001-3.png" alt="Original inline notation, page 638" width="80" height="78" style="width:0.980em;height:auto;vertical-align:-0.220em"> This may also be written in the form

[![Original typesetting, page 638](../scans/reflow-bands/p0663/b003-0.png)](../scans/reflow-bands/p0663/b003-0.png)

where we have put <img class="inline-scan" src="../scans/reflow-bands/p0663/b003-1.png" alt="Printed notation, page 638" width="1310" height="82" style="width:16.041em;height:auto;vertical-align:-0.224em"> are two new constants.

We recall that we have already met this solution for the special

[![Original typesetting on page 638, passage 4](../../scans/p0663/b004.png)](../../scans/p0663/b004.png)

<img class="inline-scan" src="../../scans/p0663/i002.png" alt="Original inline notation, page 638" width="60" height="61" style="width:0.727em;height:auto;vertical-align:-0.024em"> *Interpretation of the Solution*

In the two cases <img class="inline-scan" src="../scans/reflow-bands/p0663/b005-0.png" alt="Printed notation, page 638" width="965" height="100" style="width:11.816em;height:auto;vertical-align:-0.127em"> the solution is given by the exponential curve or by the graph of the function <img class="inline-scan" src="../../scans/p0663/i003.png" alt="Original inline notation, page 638" width="270" height="81" style="width:3.306em;height:auto;vertical-align:-0.159em"> which for large values of <img class="inline-scan" src="../../scans/p0663/i004.png" alt="Original inline notation, page 638" width="24" height="51" style="width:0.294em;height:auto;vertical-align:-0.012em"> resembles the exponential curve, or by the superposition of such curves. In these cases the process is aperiodic; that is, as the time increases the "distance" <img class="inline-scan" src="../../scans/p0663/i005.png" alt="Original inline notation, page 638" width="41" height="39" style="width:0.502em;height:auto;vertical-align:0.024em"> approaches the value 0 asymptotically without oscillating about the value <img class="inline-scan" src="../../scans/p0663/i007.png" alt="Original inline notation, page 638" width="224" height="61" style="width:2.743em;height:auto;vertical-align:-0.012em"> The motion therefore is not oscillatory. The effect of friction or *damping* is so great that it prevents the elastic force from setting up oscillatory motions.

It is quite different for <img class="inline-scan" src="../../scans/p0663/i008.png" alt="Original inline notation, page 638" width="392" height="101" style="width:4.800em;height:auto;vertical-align:-0.159em"> where the damping is so small that

[![Original typesetting on page 638, passage 6](../../scans/p0663/b006.png)](../../scans/p0663/b006.png)

here gives us *damped harmonic oscillations.* These are oscillations which follow the sine law and have the circular frequency ν = <math><msqrt><mrow><mi>k</mi><mo>/</mo><mi>m</mi><mo>−</mo><msup><mi>r</mi><mn>2</mn></msup><mo>/</mo><mn>4</mn><msup><mi>m</mi><mn>2</mn></msup></mrow></msqrt></math>, but whose amplitude, instead of being constant, is given by the expression *ae*<sup>−*rt*/2*m*</sup>. That is, the amplitude diminishes exponentially; the greater the expression *r*/2*m* is, the faster is the rate of decrease. In physical literature this damping factor is frequently called the *attenuation constant* of the damped oscillation, the term indicating that the logarithm of the amplitude decreases at the rate *r*/2*m*. A damped oscillation of this kind is illustrated in Fig. <img class="inline-scan" src="../../scans/p0663/i009.png" alt="Original inline notation, page 638" width="121" height="60" style="width:1.482em;height:auto;vertical-align:-0.012em"> As before, we call the

[![Figure 9.2](../scans/reflow-figures/0663-007-01.png)](../scans/reflow-figures/0663-007-01.png)

**Figure 9.2** Damped harmonic oscillations.

[![Original typesetting on page 638, passage 8](../../scans/p0663/b008.png)](../../scans/p0663/b008.png)

quantity <img class="inline-scan" src="../scans/reflow-inline/p0663/i010-2.png" alt="Original printed text, page 638" width="325" height="87" style="width:3.980em;height:auto;vertical-align:-0.269em"> the period of the oscillation and the quantity <img class="inline-scan" src="../scans/reflow-inline/p0663/i013-2.png" alt="Original printed text, page 638" width="73" height="85" style="width:0.894em;height:auto;vertical-align:-0.269em"> the phase displacement. For the special case <img class="inline-scan" src="../../scans/p0663/i014.png" alt="Original inline notation, page 638" width="200" height="61" style="width:2.449em;height:auto;vertical-align:0.000em"> we again obtain simple harmonic oscillations with the frequency <img class="inline-scan" src="../scans/reflow-bands/p0663/b009-0.png" alt="Printed notation, page 638" width="414" height="108" style="width:5.069em;height:auto;vertical-align:-0.225em"> the <em>natural</em> *frequency* of the undamped oscillatory system.

<a id="page-664"></a>

## Page 639

[Original page](../../scans/p0664.png)

<img class="inline-scan" src="../../scans/p0664/i001.png" alt="Original inline notation, page 639" width="56" height="41" style="width:0.659em;height:auto;vertical-align:-0.012em"> *Fulfilment of Given Initial Conditions.*

*Uniqueness of the Solution*

We have still to show that the solution with the two constants <img class="inline-scan" src="../scans/reflow-inline/p0664/i002-1.png" alt="Original inline notation, page 639" width="60" height="79" style="width:0.706em;height:auto;vertical-align:-0.224em"> and <img class="inline-scan" src="../../scans/p0664/i003.png" alt="Original inline notation, page 639" width="61" height="56" style="width:0.718em;height:auto;vertical-align:-0.188em"> can be made to fit any preassigned initial state, and also that it represents all the possible solutions of the equation. Suppose that we have to find a solution which at time <img class="inline-scan" src="../../scans/p0664/i004.png" alt="Original inline notation, page 639" width="191" height="60" style="width:2.247em;height:auto;vertical-align:0.000em"> satisfies the initial conditions <img class="inline-scan" src="../scans/reflow-inline/p0664/i005-1.png" alt="Original printed text, page 639" width="727" height="79" style="width:8.553em;height:auto;vertical-align:-0.224em"> where the numbers <img class="inline-scan" src="../scans/reflow-inline/p0664/i006-2.png" alt="Original printed text, page 639" width="69" height="78" style="width:0.812em;height:auto;vertical-align:-0.212em"> and <img class="inline-scan" src="../scans/reflow-inline/p0664/i006-4.png" alt="Original printed text, page 639" width="67" height="78" style="width:0.788em;height:auto;vertical-align:-0.212em"> can have any values. Then in case <img class="inline-scan" src="../../scans/p0664/i008.png" alt="Original inline notation, page 639" width="24" height="59" style="width:0.282em;height:auto;vertical-align:-0.012em"> of Section <img class="inline-scan" src="../../scans/p0664/i009.png" alt="Original inline notation, page 639" width="431" height="86" style="width:5.071em;height:auto;vertical-align:-0.294em"> we must put

[![Original typesetting on page 639, passage 1](../../scans/p0664/b001.png)](../../scans/p0664/b001.png)

For the constants <img class="inline-scan" src="../scans/reflow-inline/p0664/i010-1.png" alt="Original inline notation, page 639" width="62" height="77" style="width:0.729em;height:auto;vertical-align:-0.188em"> and <img class="inline-scan" src="../scans/reflow-inline/p0664/i010-3.png" alt="Original inline notation, page 639" width="61" height="77" style="width:0.718em;height:auto;vertical-align:-0.188em"> we accordingly have two linear equations, and these have the unique solutions

[![Original typesetting on page 639, passage 2](../../scans/p0664/b002.png)](../../scans/p0664/b002.png)

In case <img class="inline-scan" src="../../scans/p0664/i011.png" alt="Original inline notation, page 639" width="39" height="60" style="width:0.459em;height:auto;vertical-align:-0.012em"> the same process gives the two linear equations

[![Original typesetting on page 639, passage 3](../../scans/p0664/b003.png)](../../scans/p0664/b003.png)

<img class="inline-scan" src="../scans/reflow-inline/p0664/i012-1.png" alt="Original inline notation, page 639" width="172" height="76" style="width:2.024em;height:auto;vertical-align:-0.176em"> which <img class="inline-scan" src="../scans/reflow-inline/p0664/i012-3.png" alt="Original inline notation, page 639" width="59" height="76" style="width:0.694em;height:auto;vertical-align:-0.176em"> and <img class="inline-scan" src="../scans/reflow-inline/p0664/i012-5.png" alt="Original inline notation, page 639" width="60" height="76" style="width:0.706em;height:auto;vertical-align:-0.176em"> can again be uniquely determined. Finally, in case 3 the equations determining the constants take the form

[![Original typesetting on page 639, passage 4](../../scans/p0664/b004.png)](../../scans/p0664/b004.png)

with the solutions

[![Original typesetting on page 639, passage 5](../../scans/p0664/b005.png)](../../scans/p0664/b005.png)

Thus we have shown that the general solutions can be made to fit any arbitrary initial conditions. We have still to show that there is no other solution. For this we need show only that for a given initial state there can never be two different solutions.

If two such solutions <img class="inline-scan" src="../scans/reflow-bands/p0664/b006-0.png" alt="Printed notation, page 639" width="462" height="82" style="width:5.435em;height:auto;vertical-align:-0.217em"> existed, for which <img class="inline-scan" src="../scans/reflow-bands/p0664/b006-1.png" alt="Printed notation, page 639" width="349" height="82" style="width:4.106em;height:auto;vertical-align:-0.228em">

[![Original typesetting, page 639](../scans/reflow-bands/p0664/b006-2.png)](../scans/reflow-bands/p0664/b006-2.png)

would also be a solution of the differential equation, and we should have <img class="inline-scan" src="../scans/reflow-inline/p0664/i014-2.png" alt="Original inline notation, page 639" width="693" height="80" style="width:8.153em;height:auto;vertical-align:-0.188em"> This solution would therefore correspond to an initial state of rest, that is, to a state in which at time <img class="inline-scan" src="../scans/reflow-inline/p0664/i018-2.png" alt="Original printed text, page 639" width="190" height="65" style="width:2.235em;height:auto;vertical-align:-0.024em"> the

<a id="page-665"></a>

## Page 640

[Original page](../../scans/p0665.png)

particle is in its position of rest and has zero velocity. We must show that it can never set itself in motion. To do this we multiply both sides of the differential equation <img class="inline-scan" src="../scans/reflow-bands/p0665/b001-0.png" alt="Printed notation, page 640" width="966" height="87" style="width:11.254em;height:auto;vertical-align:-0.296em"> and recall that

[![Original typesetting, page 640](../scans/reflow-bands/p0665/b001-1.png)](../scans/reflow-bands/p0665/b001-1.png)

If we integrate between the instants <img class="inline-scan" src="../scans/reflow-bands/p0665/b001-2.png" alt="Printed notation, page 640" width="570" height="64" style="width:6.641em;height:auto;vertical-align:-0.039em"> and use the initial conditions <img class="inline-scan" src="../scans/reflow-inline/p0665/i001-2.png" alt="Original printed text, page 640" width="527" height="79" style="width:6.140em;height:auto;vertical-align:-0.221em"> we have

[![Original typesetting on page 640, passage 2](../../scans/p0665/b002.png)](../../scans/p0665/b002.png)

This equation, however, would yield a contradiction if at any time <img class="inline-scan" src="../scans/reflow-bands/p0665/b003-0.png" alt="Printed notation, page 640" width="208" height="70" style="width:2.423em;height:auto;vertical-align:-0.098em"> the function <img class="inline-scan" src="../scans/reflow-bands/p0665/b003-1.png" alt="Printed notation, page 640" width="53" height="43" style="width:0.617em;height:auto;vertical-align:-0.016em"> were different from <img class="inline-scan" src="../scans/reflow-bands/p0665/b003-2.png" alt="Printed notation, page 640" width="62" height="63" style="width:0.722em;height:auto;vertical-align:-0.040em"> For then the left-hand side of the equation would be positive, since we have taken <img class="inline-scan" src="../scans/reflow-bands/p0665/b003-3.png" alt="Printed notation, page 640" width="384" height="76" style="width:4.474em;height:auto;vertical-align:-0.190em"> to be

[![Original typesetting, page 640](../scans/reflow-bands/p0665/b003-4.png)](../scans/reflow-bands/p0665/b003-4.png)

### 9.3 The Nonhomogeneous Equation. Forced Oscillations {#chapter-09-s3}

<img class="inline-scan" src="../scans/reflow-bands/p0665/b004-0.png" alt="Printed notation, page 640" width="62" height="42" style="width:0.729em;height:auto;vertical-align:-0.017em"> <em>General Remarks. Superposition</em>

Before proceeding to the solution of the problem when an external force <i>f</i>(<i>t</i>) is present, that is, to the solution of the nonhomogeneous equation, we make the following remark.

If *wand* <img class="inline-scan" src="../../scans/p0665/i003.png" alt="Original inline notation, page 640" width="33" height="40" style="width:0.384em;height:auto;vertical-align:0.000em"> are two solutions of the nonhomogeneous equation, the

[![Original typesetting on page 640, passage 5](../../scans/p0665/b005.png)](../../scans/p0665/b005.png)

at once by <img class="inline-scan" src="../scans/reflow-inline/p0665/i004-2.png" alt="Original printed text, page 640" width="470" height="98" style="width:5.476em;height:auto;vertical-align:-0.280em"> Conversely, if <i>u</i> is a solution of the homo- geneous equation and <img class="inline-scan" src="../../scans/p0665/i007.png" alt="Original inline notation, page 640" width="35" height="41" style="width:0.408em;height:auto;vertical-align:-0.012em"> a solution of the nonhomogeneous equation, then <img class="inline-scan" src="../scans/reflow-bands/p0665/b006-0.png" alt="Printed notation, page 640" width="382" height="64" style="width:4.450em;height:auto;vertical-align:-0.110em"> is also a solution of the nonhomogeneous equation. Therefore from one <img class="inline-scan" src="../scans/reflow-inline/p0665/i009-2.png" alt="Original printed text, page 640" width="308" height="63" style="width:3.589em;height:auto;vertical-align:-0.035em"> of the nonhomogeneous equation we obtain <i>all</i> its solutions by adding the complete integral of the homogeneous equation. We therefore need find only a *single* solution of the nonhomogeneous equation. Physically this means that if we have a forced oscillation due to an external force, and superpose on it an arbitrary free oscillation, represented by a solution of the homogeneous equation, we obtain a phenomenon which satisfies the same nonhomogeneous equation as the original forced oscillation. If a frictional force is present, the free motion in the case of oscillatory motion must fade out as time goes on because of the damping factor <img class="inline-scan" src="../../scans/p0665/i013.png" alt="Original inline notation, page 640" width="249" height="66" style="width:2.901em;height:auto;vertical-align:-0.023em"> Hence for a

[![Original typesetting on page 640, passage 7](../../scans/p0665/b007.png)](../../scans/p0665/b007.png)

<img class="inline-scan" src="../../scans/p0665/i014.png" alt="Original inline notation, page 640" width="20" height="30" style="width:0.273em;height:auto;vertical-align:0.300em"> Often called a *particular integral* or particular solution.

<a id="page-666"></a>

## Page 641

[Original page](../../scans/p0666.png)

given forced vibration with friction it is immaterial what free vibration we superpose; the motion will always tend to the same final state as time goes on.

Second, we notice that the effect of a force <img class="inline-scan" src="../../scans/p0666/i001.png" alt="Original inline notation, page 641" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.288em"> can be split up in the same way as the force itself. By this we mean the following: if <img class="inline-scan" src="../../scans/p0666/i002.png" alt="Original inline notation, page 641" width="666" height="86" style="width:7.992em;height:auto;vertical-align:-0.264em"> are three functions such that

[![Original typesetting on page 641, passage 1](../../scans/p0666/b001.png)](../../scans/p0666/b001.png)

and if <img class="inline-scan" src="../../scans/p0666/i003.png" alt="Original inline notation, page 641" width="348" height="79" style="width:4.176em;height:auto;vertical-align:-0.204em"> is a solution of the differential equation <img class="inline-scan" src="../../scans/p0666/i004.png" alt="Original inline notation, page 641" width="419" height="66" style="width:5.028em;height:auto;vertical-align:-0.084em"> <img class="inline-scan" src="../scans/reflow-bands/p0666/b002-0.png" alt="Printed notation, page 641" width="873" height="87" style="width:10.476em;height:auto;vertical-align:-0.280em"> is a solution of the equation <img class="inline-scan" src="../scans/reflow-bands/p0666/b002-1.png" alt="Printed notation, page 641" width="611" height="71" style="width:7.332em;height:auto;vertical-align:-0.100em"> <img class="inline-scan" src="../scans/reflow-bands/p0666/b002-2.png" alt="Printed notation, page 641" width="177" height="87" style="width:2.124em;height:auto;vertical-align:-0.280em"> then <img class="inline-scan" src="../scans/reflow-bands/p0666/b002-3.png" alt="Printed notation, page 641" width="682" height="82" style="width:8.184em;height:auto;vertical-align:-0.220em"> is a solution of the differential equation

[![Original typesetting, page 641](../scans/reflow-bands/p0666/b002-4.png)](../scans/reflow-bands/p0666/b002-4.png)

A corresponding statement, of course, holds if <img class="inline-scan" src="../../scans/p0666/i005.png" alt="Original inline notation, page 641" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.288em"> consists of any number of terms. This simple but important fact is called the *prin-* <i>ciple</i> <img class="inline-scan" src="../scans/reflow-inline/p0666/i006-2.png" alt="Original inline notation, page 641" width="83" height="86" style="width:0.996em;height:auto;vertical-align:-0.312em"> *superposition.* The proof follows from a glance at the equation itself. By subdividing the function <img class="inline-scan" src="../../scans/p0666/i007.png" alt="Original inline notation, page 641" width="139" height="85" style="width:1.668em;height:auto;vertical-align:-0.276em"> into two or more terms we can thus split the differential equation into several equations, which in certain circumstances may be easier to manipulate.

The most important case is that of a periodic external <img class="inline-scan" src="../scans/reflow-bands/p0666/b003-0.png" alt="Printed notation, page 641" width="338" height="86" style="width:4.056em;height:auto;vertical-align:-0.292em"> Such a periodic external force can be resolved into purely periodic components by expansion in a Fourier series, and can <img class="inline-scan" src="../scans/reflow-inline/p0666/i010-2.png" alt="Original printed text, page 641" width="342" height="77" style="width:4.104em;height:auto;vertical-align:-0.192em"> be approximated to as closely as we please by a sum of a finite number of purely periodic functions. It is therefore sufficient to find the solution <img class="inline-scan" src="../scans/p0666/i011.png" alt="Original inline notation, page 641" width="199" height="63" style="width:2.388em;height:auto;vertical-align:-0.024em"> differential equation subject to the assumption that the right-hand side has the form

[![Original typesetting on page 641, passage 4](../../scans/p0666/b004.png)](../../scans/p0666/b004.png)

where <img class="inline-scan" src="../scans/reflow-inline/p0666/i012-2.png" alt="Original inline notation, page 641" width="151" height="74" style="width:1.812em;height:auto;vertical-align:-0.156em"> and <img class="inline-scan" src="../scans/reflow-inline/p0666/i012-4.png" alt="Original inline notation, page 641" width="55" height="74" style="width:0.660em;height:auto;vertical-align:-0.156em"> are arbitrary constants.

Instead of working with these trigonometric functions, we can obtain the solution more simply and neatly if we use complex notation. We <img class="inline-scan" src="../scans/reflow-inline/p0666/i013-2.png" alt="Original inline notation, page 641" width="579" height="86" style="width:6.948em;height:auto;vertical-align:-0.276em"> and the principle of superposition shows that we need only consider the differential equation

[![Original typesetting on page 641, passage 5](../../scans/p0666/b005.png)](../../scans/p0666/b005.png)

where by <img class="inline-scan" src="../../scans/p0666/i014.png" alt="Original inline notation, page 641" width="34" height="42" style="width:0.408em;height:auto;vertical-align:0.012em"> we mean an arbitrary real or complex constant. Such a differential equation actually represents two real differential equations. For if we split the right-hand side into two terms by taking, for

[![Original typesetting on page 641, passage 6](../../scans/p0666/b006.png)](../../scans/p0666/b006.png)

<img class="inline-scan" src="../../scans/p0666/i015.png" alt="Original inline notation, page 641" width="21" height="31" style="width:0.286em;height:auto;vertical-align:0.286em"> Provided that it is continuous and sectionally smooth <img class="inline-scan" src="../../scans/p0666/i016.png" alt="Original inline notation, page 641" width="247" height="73" style="width:3.368em;height:auto;vertical-align:-0.314em"> which is the most important case in physics.

<a id="page-667"></a>

## Page 642

[Original page](../../scans/p0667.png)

and <img class="inline-scan" src="../scans/reflow-bands/p0667/b001-0.png" alt="Printed notation, page 642" width="869" height="77" style="width:10.325em;height:auto;vertical-align:-0.135em"> combine to form the solution <img class="inline-scan" src="../scans/reflow-bands/p0667/b001-1.png" alt="Printed notation, page 642" width="439" height="75" style="width:5.216em;height:auto;vertical-align:-0.230em"> of the *complex* differential equation. Conversely, if we first solve the differential equations in complex form, the real part of the solution gives us the function <img class="inline-scan" src="../../scans/p0667/i001.png" alt="Original inline notation, page 642" width="68" height="58" style="width:0.808em;height:auto;vertical-align:-0.178em"> and the imaginary part the function <img class="inline-scan" src="../../scans/p0667/i002.png" alt="Original inline notation, page 642" width="88" height="58" style="width:1.046em;height:auto;vertical-align:-0.214em">

<img class="inline-scan" src="../../scans/p0667/i003.png" alt="Original inline notation, page 642" width="62" height="62" style="width:0.729em;height:auto;vertical-align:0.012em"> *Solution of the Nonhomogeneous Equation*

We solve Equation <img class="inline-scan" src="../../scans/p0667/i004.png" alt="Original inline notation, page 642" width="96" height="79" style="width:1.141em;height:auto;vertical-align:-0.178em"> by a device suggested naturally by intuition. We assume that <img class="inline-scan" src="../../scans/p0667/i005.png" alt="Original inline notation, page 642" width="36" height="41" style="width:0.428em;height:auto;vertical-align:0.012em"> is real and (for the time being) that <img class="inline-scan" src="../../scans/p0667/i006.png" alt="Original inline notation, page 642" width="216" height="68" style="width:2.566em;height:auto;vertical-align:-0.119em"> We now make the guess that a motion will exist which has the same <img class="inline-scan" src="../scans/reflow-inline/p0667/i011-1.png" alt="Original printed text, page 642" width="276" height="83" style="width:3.279em;height:auto;vertical-align:-0.285em"> as the periodic external force, and we accordingly attempt to find a solution of the differential equation in the form

[![Original typesetting on page 642, passage 2](../../scans/p0667/b002.png)](../../scans/p0667/b002.png)

where we have only to determine the factor <img class="inline-scan" src="../../scans/p0667/i012.png" alt="Original inline notation, page 642" width="68" height="55" style="width:0.808em;height:auto;vertical-align:-0.154em"> which is independent of the time. If we substitute this expression and its derivatives <img class="inline-scan" src="../../scans/p0667/i013.png" alt="Original inline notation, page 642" width="135" height="56" style="width:1.604em;height:auto;vertical-align:-0.012em"> <img class="inline-scan" src="../../scans/p0667/i014.png" alt="Original inline notation, page 642" width="826" height="75" style="width:9.814em;height:auto;vertical-align:-0.131em"> in the differential equation and remove the common factor <img class="inline-scan" src="../../scans/p0667/i015.png" alt="Original inline notation, page 642" width="129" height="64" style="width:1.533em;height:auto;vertical-align:0.000em"> we obtain the equation

[![Original typesetting on page 642, passage 3](../../scans/p0667/b003.png)](../../scans/p0667/b003.png)

Conversely, we see that for this value of <img class="inline-scan" src="../../scans/p0667/i016.png" alt="Original inline notation, page 642" width="43" height="43" style="width:0.511em;height:auto;vertical-align:-0.012em"> the expression <img class="inline-scan" src="../scans/reflow-inline/p0667/i017-1.png" alt="Original inline notation, page 642" width="173" height="66" style="width:2.055em;height:auto;vertical-align:-0.024em"> is actually a solution of the differential equation. To express the meaning of this result clearly, however, we must perform a few transformations.

We begin by writing the complex factor <img class="inline-scan" src="../../scans/p0667/i018.png" alt="Original inline notation, page 642" width="44" height="43" style="width:0.523em;height:auto;vertical-align:0.000em"> in the form

[![Original typesetting on page 642, passage 4](../../scans/p0667/b004.png)](../../scans/p0667/b004.png)

where the positive "distortion factor" <img class="inline-scan" src="../../scans/p0667/i019.png" alt="Original inline notation, page 642" width="42" height="39" style="width:0.499em;height:auto;vertical-align:-0.012em"> and the "phase displacement" <img class="inline-scan" src="../scans/reflow-bands/p0667/b005-0.png" alt="Printed notation, page 642" width="99" height="64" style="width:1.176em;height:auto;vertical-align:0.019em"> are expressed in terms of the given quantities <img class="inline-scan" src="../scans/reflow-bands/p0667/b005-1.png" alt="Printed notation, page 642" width="295" height="77" style="width:3.505em;height:auto;vertical-align:-0.171em"> by the equations

[![Original typesetting on page 642, passage 6](../../scans/p0667/b006.png)](../../scans/p0667/b006.png)

With this notation our solution takes the form

[![Original typesetting on page 642, passage 7](../../scans/p0667/b007.png)](../../scans/p0667/b007.png)

and the meaning of the result is as follows: to the force <img class="inline-scan" src="../scans/reflow-inline/p0667/i020-1.png" alt="Original inline notation, page 642" width="279" height="64" style="width:3.315em;height:auto;vertical-align:-0.012em"> there

[![Original typesetting on page 642, passage 8](../../scans/p0667/b008.png)](../../scans/p0667/b008.png)

<a id="page-668"></a>

## Page 643

[Original page](../../scans/p0668.png)

Hence we see that the effect is a function of the same type as the force, that is, an undamped oscillation. This oscillation differs from the oscillation representing the force in that the amplitude is increased in the ratio <img class="inline-scan" src="../scans/p0668/i001.png" alt="Original inline notation, page 643" width="149" height="59" style="width:1.788em;height:auto;vertical-align:-0.024em"> and the phase is altered by the angle <img class="inline-scan" src="../../scans/p0668/i002.png" alt="Original inline notation, page 643" width="115" height="64" style="width:1.380em;height:auto;vertical-align:-0.048em"> Of course, it is easy to obtain the same result without using the complex notation, but at the cost of somewhat longer calculations.

According to the remark at the beginning of this section, by finding this one solution we have completely solved the problem; for by superposing any free oscillation we can obtain the most general forced oscillation.

Collecting the results, we state the following: *The complete integral of the differential equation*

[![Original typesetting, page 643](../scans/reflow-bands/p0668/b002-0.png)](../scans/reflow-bands/p0668/b002-0.png)

<em>(where</em> <img class="inline-scan" src="../scans/reflow-bands/p0668/b002-1.png" alt="Printed notation, page 643" width="1007" height="90" style="width:12.331em;height:auto;vertical-align:-0.250em"> <em>where</em> <img class="inline-scan" src="../scans/reflow-bands/p0668/b002-2.png" alt="Printed notation, page 643" width="253" height="65" style="width:3.098em;height:auto;vertical-align:-0.066em"> <em>complete integral</em> <img class="inline-scan" src="../scans/reflow-bands/p0668/b002-3.png" alt="Printed notation, page 643" width="84" height="87" style="width:1.029em;height:auto;vertical-align:-0.323em"> <img class="inline-scan" src="../scans/reflow-bands/p0668/b002-4.png" alt="Printed notation, page 643" width="105" height="64" style="width:1.260em;height:auto;vertical-align:-0.005em"> <em>homogeneous equation</em> <img class="inline-scan" src="../scans/reflow-bands/p0668/b002-5.png" alt="Printed notation, page 643" width="683" height="70" style="width:8.196em;height:auto;vertical-align:-0.101em"> and the quantities <img class="inline-scan" src="../scans/reflow-bands/p0668/b002-6.png" alt="Printed notation, page 643" width="44" height="42" style="width:0.528em;height:auto;vertical-align:-0.041em"> and

[![Original typesetting, page 643](../scans/reflow-bands/p0668/b002-7.png)](../scans/reflow-bands/p0668/b002-7.png)

The constants in this general solution leave us the possibility of making the solution suit an arbitrary initial state, that is, for arbitrarily assigned values of <img class="inline-scan" src="../scans/reflow-inline/p0668/i003-1.png" alt="Original inline notation, page 643" width="68" height="78" style="width:0.816em;height:auto;vertical-align:-0.192em"> and <img class="inline-scan" src="../scans/reflow-inline/p0668/i003-3.png" alt="Original inline notation, page 643" width="67" height="78" style="width:0.804em;height:auto;vertical-align:-0.192em"> the constants can be chosen in such a way

[![Original typesetting on page 643, passage 3](../../scans/p0668/b003.png)](../../scans/p0668/b003.png)

<i>c</i>. <i>The Resonance Curve</i>

[![Original typesetting on page 643, passage 4](../../scans/p0668/b004.png)](../../scans/p0668/b004.png)

To acquire a grasp of the solution which we have obtained and of its significance in applications, we shall study the distortion factor <img class="inline-scan" src="../scans/p0668/i005.png" alt="Original inline notation, page 643" width="210" height="44" style="width:2.520em;height:auto;vertical-align:-0.036em"> function of the "exciting frequency" <img class="inline-scan" src="../../scans/p0668/i006.png" alt="Original inline notation, page 643" width="75" height="52" style="width:0.900em;height:auto;vertical-align:-0.168em"> that is, the function

[![Original typesetting on page 643, passage 5](../../scans/p0668/b005.png)](../../scans/p0668/b005.png)

Such a detailed investigation is motivated by the fact that for given constants <img class="inline-scan" src="../scans/reflow-inline/p0668/i007-2.png" alt="Original inline notation, page 643" width="240" height="73" style="width:2.880em;height:auto;vertical-align:-0.132em"> or as we say for a given "oscillatory system," we can think of the system as being acted on by periodic exciting forces of very different circular frequencies, and it is important to consider the solution of the differential equation for these widely different exciting forces. In order to describe the function conveniently we introduce the quantity <img class="inline-scan" src="../scans/reflow-inline/p0668/i008-1.png" alt="Original printed text, page 643" width="455" height="106" style="width:5.460em;height:auto;vertical-align:-0.192em"> This number <img class="inline-scan" src="../scans/reflow-inline/p0668/i009-2.png" alt="Original printed text, page 643" width="84" height="78" style="width:1.008em;height:auto;vertical-align:-0.180em"> is the circular frequency which the system would have for free oscillations if the friction <img class="inline-scan" src="../../scans/p0668/i012.png" alt="Original inline notation, page 643" width="32" height="42" style="width:0.384em;height:auto;vertical-align:-0.012em"> were zero; or,

<a id="page-669"></a>

## Page 644

[Original page](../../scans/p0669.png)

briefly, the *natural frequency of the undamped system* <img class="inline-scan" src="../scans/reflow-inline/p0669/i001-1.png" alt="Original inline notation, page 644" width="389" height="85" style="width:4.862em;height:auto;vertical-align:-0.288em"> The actual frequency of the free system, owing to the friction <img class="inline-scan" src="../../scans/p0669/i002.png" alt="Original inline notation, page 644" width="53" height="54" style="width:0.617em;height:auto;vertical-align:-0.140em"> is not equal to <img class="inline-scan" src="../scans/reflow-inline/p0669/i003-2.png" alt="Original printed text, page 644" width="103" height="78" style="width:1.200em;height:auto;vertical-align:-0.198em"> but is instead

[![Original typesetting on page 644, passage 1](../../scans/p0669/b001.png)](../../scans/p0669/b001.png)

system has no frequency; it is aperiodic.)

The function <img class="inline-scan" src="../../scans/p0669/i004.png" alt="Original inline notation, page 644" width="162" height="84" style="width:1.887em;height:auto;vertical-align:-0.233em"> tends asymptotically to the value zero as the exciting frequency tends to infinity, and, in fact, it vanishes to the order <img class="inline-scan" src="../scans/reflow-bands/p0669/b002-0.png" alt="Printed notation, page 644" width="167" height="85" style="width:1.946em;height:auto;vertical-align:-0.249em"> Furthermore, <img class="inline-scan" src="../scans/reflow-bands/p0669/b002-1.png" alt="Printed notation, page 644" width="411" height="87" style="width:4.788em;height:auto;vertical-align:-0.273em"> in other words, an exciting force of frequency zero and magnitude one, that is, a constant force of magnitude one, gives rise to a displacement of the oscillatory system amounting to <img class="inline-scan" src="../scans/reflow-inline/p0669/i005-2.png" alt="Original printed text, page 644" width="124" height="88" style="width:1.445em;height:auto;vertical-align:-0.291em"> In the region of positive values of <img class="inline-scan" src="../scans/reflow-inline/p0669/i008-2.png" alt="Original printed text, page 644" width="57" height="65" style="width:0.664em;height:auto;vertical-align:-0.023em"> the derivative <img class="inline-scan" src="../../scans/p0669/i009.png" alt="Original inline notation, page 644" width="185" height="84" style="width:2.155em;height:auto;vertical-align:-0.245em"> cannot vanish except where the derivative of the expression <img class="inline-scan" src="../scans/reflow-bands/p0669/b003-0.png" alt="Printed notation, page 644" width="675" height="84" style="width:7.864em;height:auto;vertical-align:-0.260em"> vanishes, that is, for a value <img class="inline-scan" src="../scans/reflow-bands/p0669/b003-1.png" alt="Printed notation, page 644" width="434" height="79" style="width:5.056em;height:auto;vertical-align:-0.190em"> for which the equation

[![Original typesetting on page 644, passage 4](../../scans/p0669/b004.png)](../../scans/p0669/b004.png)

holds. In order that such a value may exist we must obviously have

[![Original typesetting on page 644, passage 5](../../scans/p0669/b005.png)](../../scans/p0669/b005.png)

Since the function <img class="inline-scan" src="../../scans/p0669/i010.png" alt="Original inline notation, page 644" width="160" height="85" style="width:1.864em;height:auto;vertical-align:-0.233em"> is positive everywhere, increases monotonically for small values of <img class="inline-scan" src="../../scans/p0669/i011.png" alt="Original inline notation, page 644" width="75" height="53" style="width:0.874em;height:auto;vertical-align:-0.163em"> and vanishes at infinity, this value <img class="inline-scan" src="../../scans/p0669/i012.png" alt="Original inline notation, page 644" width="82" height="57" style="width:0.955em;height:auto;vertical-align:-0.221em"> must give a maximum. We call this frequency <img class="inline-scan" src="../../scans/p0669/i013.png" alt="Original inline notation, page 644" width="83" height="56" style="width:0.967em;height:auto;vertical-align:-0.210em"> the "resonance frequency" of the system.

By substituting this expression for <img class="inline-scan" src="../../scans/p0669/i014.png" alt="Original inline notation, page 644" width="85" height="57" style="width:0.990em;height:auto;vertical-align:-0.198em"> we find that the value of the maximum is

[![Original typesetting, page 644](../scans/reflow-bands/p0669/b006-0.png)](../scans/reflow-bands/p0669/b006-0.png)

<img class="inline-scan" src="../scans/p0669/i015.png" alt="Original inline notation, page 644" width="351" height="73" style="width:4.089em;height:auto;vertical-align:-0.163em"> this value increases beyond all bounds. For <img class="inline-scan" src="../../scans/p0669/i016.png" alt="Original inline notation, page 644" width="217" height="74" style="width:2.528em;height:auto;vertical-align:-0.163em"> that is, for an undamped oscillatory system, the function <img class="inline-scan" src="../../scans/p0669/i017.png" alt="Original inline notation, page 644" width="160" height="84" style="width:1.864em;height:auto;vertical-align:-0.233em"> has an infinite discontinuity at the value <img class="inline-scan" src="../../scans/p0669/i018.png" alt="Original inline notation, page 644" width="287" height="57" style="width:3.344em;height:auto;vertical-align:-0.175em"> This is a limiting case to which we shall give special consideration later.

The graph of the function <img class="inline-scan" src="../../scans/p0669/i019.png" alt="Original inline notation, page 644" width="160" height="84" style="width:1.864em;height:auto;vertical-align:-0.233em"> is called the *resonance curve* of the system. The fact that for <img class="inline-scan" src="../../scans/p0669/i020.png" alt="Original inline notation, page 644" width="268" height="57" style="width:3.122em;height:auto;vertical-align:-0.198em"> (and consequently for small values of <i>r</i> in the neighborhood of the natural frequency) the distortion of amplitude at <img class="inline-scan" src="../scans/reflow-inline/p0669/i022-2.png" alt="Original inline notation, page 644" width="331" height="88" style="width:3.856em;height:auto;vertical-align:-0.256em"> particularly large is the mathematical expression of the "phenomenon of resonance," which for fixed values of <i>m</i> and <i>k</i> is more and more evident as <img class="inline-scan" src="../../scans/p0669/i024.png" alt="Original inline notation, page 644" width="32" height="42" style="width:0.373em;height:auto;vertical-align:0.000em"> becomes smaller and smaller.

<a id="page-670"></a>

## Page 645

[Original page](../../scans/p0670.png)

In Fig <img class="inline-scan" src="../scans/reflow-bands/p0670/b001-0.png" alt="Printed notation, page 645" width="95" height="59" style="width:1.188em;height:auto;vertical-align:-0.043em"> we have sketched a family of resonance curves, all corresponding to the values <img class="inline-scan" src="../scans/reflow-bands/p0670/b001-1.png" alt="Printed notation, page 645" width="609" height="70" style="width:7.613em;height:auto;vertical-align:-0.154em"> and consequently to <img class="inline-scan" src="../scans/reflow-bands/p0670/b001-2.png" alt="Printed notation, page 645" width="248" height="75" style="width:3.100em;height:auto;vertical-align:-0.217em"> but with different values of <img class="inline-scan" src="../../scans/p0670/i002.png" alt="Original inline notation, page 645" width="259" height="77" style="width:3.238em;height:auto;vertical-align:-0.200em"> We see that for small values of Dwell-marked resonance occurs near <img class="inline-scan" src="../scans/reflow-inline/p0670/i004-2.png" alt="Original printed text, page 645" width="231" height="69" style="width:2.888em;height:auto;vertical-align:-0.138em"> in the limiting case <img class="inline-scan" src="../scans/reflow-inline/p0670/i005-2.png" alt="Original printed text, page 645" width="213" height="80" style="width:2.663em;height:auto;vertical-align:-0.275em"> there would be an infinite discontinuity of φ(ω) at ω = 1, instead of a maximum. As *D* increases the maxima move towards the left, and for the value <img class="inline-scan" src="../../scans/p0670/i007.png" alt="Original inline notation, page 645" width="351" height="88" style="width:4.388em;height:auto;vertical-align:-0.175em"> we have <img class="inline-scan" src="../scans/reflow-inline/p0670/i008-1.png" alt="Original printed text, page 645" width="251" height="73" style="width:3.138em;height:auto;vertical-align:-0.188em"> In this last case the point where the tangent is horizontal has moved

[![Figure 9.3](../scans/reflow-figures/0670-002-01.png)](../scans/reflow-figures/0670-002-01.png)

**Figure 9.3** Resonance curves.

to the origin, and the maximum has disappeared. If <img class="inline-scan" src="../scans/reflow-bands/p0670/b003-0.png" alt="Printed notation, page 645" width="368" height="90" style="width:4.600em;height:auto;vertical-align:-0.193em"> there is no zero of <img class="inline-scan" src="../../scans/p0670/i013.png" alt="Original inline notation, page 645" width="193" height="70" style="width:2.413em;height:auto;vertical-align:-0.150em"> the resonance curve no longer has a maximum, and resonance no longer occurs.

In general, the resonance phenomenon ceases as soon as the condition

[![Original typesetting on page 645, passage 4](../../scans/p0670/b004.png)](../../scans/p0670/b004.png)

becomes true. In the case of the equality sign, the resonance curve reaches its greatest height <img class="inline-scan" src="../scans/reflow-bands/p0670/b005-0.png" alt="Printed notation, page 645" width="800" height="86" style="width:10.000em;height:auto;vertical-align:-0.242em"> its tangent is horizontal there, and after an initial course which is almost horizontal it declines towards zero.

<a id="page-671"></a>

## Page 646

[Original page](../../scans/p0671.png)

<img class="inline-scan" src="../../scans/p0671/i001.png" alt="Original inline notation, page 646" width="60" height="62" style="width:0.699em;height:auto;vertical-align:-0.023em"> *Further Discussion of the Oscillation*

We cannot, however, remain content with the above discussion. To really understand the phenomenon of forced motion an additional point needs to be emphasized. The particular integral <img class="inline-scan" src="../scans/reflow-inline/p0671/i002-1.png" alt="Original inline notation, page 646" width="317" height="73" style="width:3.766em;height:auto;vertical-align:-0.071em"> is to be regarded as a *limiting state* which the complete integral

[![Original typesetting on page 646, passage 1](../../scans/p0671/b001.png)](../../scans/p0671/b001.png)

approaches more and more closely *as time goes on,* since the free oscillation <img class="inline-scan" src="../scans/reflow-bands/p0671/b002-0.png" alt="Printed notation, page 646" width="390" height="73" style="width:4.634em;height:auto;vertical-align:-0.195em"> superposed on the particular integral fades away with the passage of time. This fading away will take place slowly if <img class="inline-scan" src="../../scans/p0671/i003.png" alt="Original inline notation, page 646" width="33" height="41" style="width:0.392em;height:auto;vertical-align:-0.012em"> is small, rapidly if <img class="inline-scan" src="../../scans/p0671/i004.png" alt="Original inline notation, page 646" width="33" height="41" style="width:0.392em;height:auto;vertical-align:0.000em"> is large.

Let us suppose, for example, that at the beginning of the motion, that is, at time <img class="inline-scan" src="../../scans/p0671/i005.png" alt="Original inline notation, page 646" width="210" height="73" style="width:2.495em;height:auto;vertical-align:-0.143em"> the system is at rest, so that <img class="inline-scan" src="../scans/reflow-inline/p0671/i006-1.png" alt="Original inline notation, page 646" width="306" height="80" style="width:3.636em;height:auto;vertical-align:-0.214em"> and <img class="inline-scan" src="../scans/reflow-inline/p0671/i007-1.png" alt="Original printed text, page 646" width="321" height="81" style="width:3.814em;height:auto;vertical-align:-0.238em"> From this we can determine the constants <img class="inline-scan" src="../scans/reflow-inline/p0671/i009-2.png" alt="Original printed text, page 646" width="62" height="81" style="width:0.737em;height:auto;vertical-align:-0.238em"> and <img class="inline-scan" src="../scans/reflow-inline/p0671/i009-4.png" alt="Original printed text, page 646" width="82" height="81" style="width:0.974em;height:auto;vertical-align:-0.238em"> and we see at once that they are <i>not</i> both zero. Even when the exciting frequency is approximately or exactly equal to <img class="inline-scan" src="../../scans/p0671/i011.png" alt="Original inline notation, page 646" width="103" height="56" style="width:1.224em;height:auto;vertical-align:-0.190em"> so that resonance occurs, the relatively large amplitude <img class="inline-scan" src="../scans/reflow-inline/p0671/i013-2.png" alt="Original printed text, page 646" width="358" height="88" style="width:4.253em;height:auto;vertical-align:-0.273em"> will not at first appear. On the contrary, it will be masked by the function <img class="inline-scan" src="../scans/reflow-bands/p0671/b003-0.png" alt="Printed notation, page 646" width="410" height="73" style="width:4.871em;height:auto;vertical-align:-0.218em"> and will first make its appearance when this function fades away; that is, it will appear more slowly as <img class="inline-scan" src="../../scans/p0671/i015.png" alt="Original inline notation, page 646" width="32" height="40" style="width:0.380em;height:auto;vertical-align:0.000em"> grows smaller.

For the undamped system, that is, for <img class="inline-scan" src="../../scans/p0671/i016.png" alt="Original inline notation, page 646" width="218" height="73" style="width:2.590em;height:auto;vertical-align:-0.154em"> our solution fails when the exciting frequency is equal to the natural circular frequency <img class="inline-scan" src="../../scans/p0671/i017.png" alt="Original inline notation, page 646" width="431" height="109" style="width:5.121em;height:auto;vertical-align:-0.226em"> for then <img class="inline-scan" src="../../scans/p0671/i018.png" alt="Original inline notation, page 646" width="186" height="85" style="width:2.210em;height:auto;vertical-align:-0.214em"> is infinite. We therefore cannot obtain a

[![Original typesetting, page 646](../scans/reflow-bands/p0671/b004-0.png)](../scans/reflow-bands/p0671/b004-0.png)

however, at once obtain a particular solution in the form <img class="inline-scan" src="../scans/reflow-bands/p0671/b004-1.png" alt="Printed notation, page 646" width="391" height="69" style="width:4.646em;height:auto;vertical-align:-0.064em"> If we substitute this expression in the differential equation, remembering that

[![Original typesetting on page 646, passage 5](../../scans/p0671/b005.png)](../../scans/p0671/b005.png)

we have

[![Original typesetting, page 646](../scans/reflow-bands/p0671/b006-0.png)](../scans/reflow-bands/p0671/b006-0.png)

and, since <img class="inline-scan" src="../scans/reflow-bands/p0671/b006-1.png" alt="Printed notation, page 646" width="340" height="76" style="width:4.040em;height:auto;vertical-align:-0.147em">

[![Original typesetting, page 646](../scans/reflow-bands/p0671/b006-2.png)](../scans/reflow-bands/p0671/b006-2.png)

Thus *when resonance occurs in an undamped system we have* <i>a</i> <i>solution</i>

[![Original typesetting on page 646, passage 7](../../scans/p0671/b007.png)](../../scans/p0671/b007.png)

<a id="page-672"></a>

## Page 647

[Original page](../../scans/p0672.png)

and when <img class="inline-scan" src="../scans/reflow-inline/p0672/i001-2.png" alt="Original printed text, page 647" width="475" height="92" style="width:5.700em;height:auto;vertical-align:-0.336em"> we have

[![Original typesetting on page 647, passage 1](../../scans/p0672/b001.png)](../../scans/p0672/b001.png)

We thus see that we have found a function which may be referred to as an oscillation, but whose amplitude increases proportionally with the time. The superposed free oscillation does not fade away since it is undamped; but it retains its original amplitude and becomes unimportant in comparison with the increasing amplitude of the special forced oscillation. The fact that in this case the solution oscillates backward and forward between positive and negative bounds which continually increase as time goes on represents the real meaning of the infinite discontinuity of the resonance function for an undamped system.

<img class="inline-scan" src="../scans/p0672/i002.png" alt="Original inline notation, page 647" width="57" height="42" style="width:0.677em;height:auto;vertical-align:0.000em"> *Remarks on the Construction of Recording Instruments*

In a great variety of applications in physics and engineering the discussion in the previous subsection is of the utmost importance. With many instruments, such as galvanometers, seismographs, oscillatory electrical circuits in radio receivers, and microphone diaphragms, the problem is to record an oscillatory displacement <img class="inline-scan" src="../../scans/p0672/i003.png" alt="Original inline notation, page 647" width="41" height="35" style="width:0.492em;height:auto;vertical-align:0.048em"> due to an external periodic force. In such cases the quantity <img class="inline-scan" src="../../scans/p0672/i004.png" alt="Original inline notation, page 647" width="41" height="35" style="width:0.492em;height:auto;vertical-align:0.024em"> satisfies our differential equation, at least to a first approximation.

[![Original typesetting, page 647](../scans/reflow-bands/p0672/b003-0.png)](../scans/reflow-bands/p0672/b003-0.png)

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

values of <img class="inline-scan" src="../scans/reflow-inline/p0673/i002-1.png" alt="Original inline notation, page 648" width="25" height="73" style="width:0.319em;height:auto;vertical-align:-0.191em"> or <img class="inline-scan" src="../scans/reflow-inline/p0673/i002-3.png" alt="Original inline notation, page 648" width="415" height="73" style="width:5.298em;height:auto;vertical-align:-0.191em"> the effect of the exciting frequency on the displacement <i>x</i> will be hardly perceptible. On the other hand, all exciting frequencies in the neighborhood of <img class="inline-scan" src="../../scans/p0673/i004.png" alt="Original inline notation, page 648" width="96" height="54" style="width:1.226em;height:auto;vertical-align:-0.217em"> the (circular) resonance frequency, will markedly affect the quantity <i>x</i>.

In the construction of physical measuring and recording apparatus the constants <img class="inline-scan" src="../scans/reflow-inline/p0673/i006-2.png" alt="Original inline notation, page 648" width="152" height="68" style="width:1.940em;height:auto;vertical-align:-0.166em"> and <i>k</i> are at our disposal, at least within wide limits. These should be chosen so that the shape of the resonance curve is as well adapted as possible to the special requirements of the measurement in question. Here two considerations predominate. First, it is desirable that the apparatus should be as sensitive as <img class="inline-scan" src="../scans/p0673/i007.png" alt="Original inline notation, page 648" width="287" height="78" style="width:3.664em;height:auto;vertical-align:-0.306em"> that is, for all frequencies <img class="inline-scan" src="../../scans/p0673/i008.png" alt="Original inline notation, page 648" width="48" height="35" style="width:0.613em;height:auto;vertical-align:0.013em"> in question the value of <img class="inline-scan" src="../../scans/p0673/i009.png" alt="Original inline notation, page 648" width="37" height="33" style="width:0.472em;height:auto;vertical-align:0.038em"> should be as large as possible. For small values of <img class="inline-scan" src="../scans/reflow-inline/p0673/i010-1.png" alt="Original inline notation, page 648" width="164" height="51" style="width:2.093em;height:auto;vertical-align:-0.140em"> we have seen, <img class="inline-scan" src="../../scans/p0673/i011.png" alt="Original inline notation, page 648" width="37" height="33" style="width:0.472em;height:auto;vertical-align:0.051em"> is approximately proportional to <img class="inline-scan" src="../../scans/p0673/i012.png" alt="Original inline notation, page 648" width="116" height="73" style="width:1.481em;height:auto;vertical-align:-0.179em"> so that the number <img class="inline-scan" src="../../scans/p0673/i013.png" alt="Original inline notation, page 648" width="98" height="73" style="width:1.251em;height:auto;vertical-align:-0.166em"> is a measure of the sensitiveness of the instrument for small exciting frequencies. The sensitiveness can therefore be increased by increasing <img class="inline-scan" src="../../scans/p0673/i014.png" alt="Original inline notation, page 648" width="116" height="73" style="width:1.481em;height:auto;vertical-align:-0.179em"> that is, by weakening the restoring force.

[![Original typesetting on page 648, passage 3](../../scans/p0673/b003.png)](../../scans/p0673/b003.png)

adequate approximation to the exciting force. We then say that the apparatus records the exciting force <img class="inline-scan" src="../../scans/p0673/i016.png" alt="Original inline notation, page 648" width="130" height="79" style="width:1.660em;height:auto;vertical-align:-0.281em"> with relative freedom from distortion if for all circular frequencies <img class="inline-scan" src="../../scans/p0673/i017.png" alt="Original inline notation, page 648" width="447" height="78" style="width:5.706em;height:auto;vertical-align:-0.243em"> the distortion factor has approximately the same value. This condition is indispensable if we wish to derive conclusions about the exciting process directly from the behavior of the apparatus; if, for example, a recorder or radio is to reproduce both high and low musical notes with an approximately correct ratio of intensity. The requirement that the reproduction should be relatively "distortionless" can

[![Original typesetting on page 648, passage 4](../../scans/p0673/b004.png)](../../scans/p0673/b004.png)

<img class="inline-scan" src="../../scans/p0673/i018.png" alt="Original inline notation, page 648" width="21" height="29" style="width:0.290em;height:auto;vertical-align:0.331em"> Since, for example, it is imperceptible to the human <img class="inline-scan" src="../../scans/p0673/i019.png" alt="Original inline notation, page 648" width="110" height="39" style="width:1.517em;height:auto;vertical-align:0.000em">

<a id="page-674"></a>

## Page 649

[Original page](../../scans/p0674.png)

[![Original typesetting on page 649, passage 1](../../scans/p0674/b001.png)](../../scans/p0674/b001.png)

never be satisfied exactly, since no portion of the resonance curve is exactly horizontal. We can, however, attempt to choose the constants <img class="inline-scan" src="../scans/reflow-inline/p0674/i001-1.png" alt="Original inline notation, page 649" width="253" height="69" style="width:3.265em;height:auto;vertical-align:-0.129em"> of the apparatus in such a way that no marked resonance occurs, and also in such a way that the curve has a horizontal tangent at the beginning, so that <img class="inline-scan" src="../../scans/p0674/i002.png" alt="Original inline notation, page 649" width="305" height="70" style="width:3.935em;height:auto;vertical-align:-0.219em"> remains approximately constant for small values of <img class="inline-scan" src="../../scans/p0674/i003.png" alt="Original inline notation, page 649" width="68" height="39" style="width:0.877em;height:auto;vertical-align:-0.013em"> As we have learned above, we can do this by putting

[![Original typesetting on page 649, passage 2](../../scans/p0674/b002.png)](../../scans/p0674/b002.png)

Given a constant <img class="inline-scan" src="../../scans/p0674/i004.png" alt="Original inline notation, page 649" width="57" height="38" style="width:0.735em;height:auto;vertical-align:-0.026em"> and a constant <img class="inline-scan" src="../../scans/p0674/i005.png" alt="Original inline notation, page 649" width="60" height="68" style="width:0.774em;height:auto;vertical-align:-0.155em"> we can satisfy this requirement by adjusting the friction <img class="inline-scan" src="../../scans/p0674/i006.png" alt="Original inline notation, page 649" width="30" height="37" style="width:0.387em;height:auto;vertical-align:0.000em"> properly, for example, by inserting a properly chosen resistance in an electrical circuit. The resonance curve then shows <img class="inline-scan" src="../scans/reflow-inline/p0674/i007-1.png" alt="Original inline notation, page 649" width="70" height="58" style="width:0.903em;height:auto;vertical-align:0.000em"> that from the frequency <img class="inline-scan" src="../../scans/p0674/i008.png" alt="Original inline notation, page 649" width="39" height="56" style="width:0.503em;height:auto;vertical-align:-0.039em"> to circular frequencies near the natural circular frequency <img class="inline-scan" src="../scans/reflow-inline/p0674/i009-2.png" alt="Original inline notation, page 649" width="76" height="64" style="width:0.981em;height:auto;vertical-align:-0.348em"> of the undamped system the instrument is nearly distortionless, and that above this frequency the damping is considerable. We therefore obtain relative freedom from distortion in a given interval of frequencies by first choosing <img class="inline-scan" src="../../scans/p0674/i010.png" alt="Original inline notation, page 649" width="58" height="39" style="width:0.748em;height:auto;vertical-align:-0.039em"> so small and <img class="inline-scan" src="../../scans/p0674/i011.png" alt="Original inline notation, page 649" width="40" height="57" style="width:0.516em;height:auto;vertical-align:-0.013em"> so large that the natural circular frequency <img class="inline-scan" src="../../scans/p0674/i012.png" alt="Original inline notation, page 649" width="76" height="55" style="width:0.981em;height:auto;vertical-align:-0.245em"> of the undamped system is greater than any of the exciting circular frequencies under consideration, and then choosing a damping factor <img class="inline-scan" src="../scans/p0674/i013.png" alt="Original inline notation, page 649" width="123" height="57" style="width:1.587em;height:auto;vertical-align:0.000em"> accordance with the equation <img class="inline-scan" src="../scans/reflow-inline/p0674/i015-2.png" alt="Original printed text, page 649" width="481" height="84" style="width:6.206em;height:auto;vertical-align:-0.323em">
