from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
from docx.enum.text import WD_TAB_ALIGNMENT
from pathlib import Path
import pandas as pd,os,textwrap
os.chdir(Path(__file__).parent)
d=Document();s=d.sections[0]
s.page_width=Mm(210);s.page_height=Mm(297)
s.left_margin=s.right_margin=Mm(25);s.top_margin=Mm(24);s.bottom_margin=Mm(23)
s.header_distance=s.footer_distance=Mm(13)
style=d.styles['Normal'];style.font.name='Times New Roman';style.font.size=Pt(12);style.font.color.rgb=RGBColor(0,0,0)
style.paragraph_format.space_after=Pt(0)
def node(parent,name,**opts):
 x=E('w:'+name)
 for k,v in opts.items():x.set(qn('w:'+k),str(v))
 parent.append(x);return x
def fmt(q,t,size=12,b=False,align=0,line=1.0,gap=0,font='Times New Roman'):
 q.alignment=align;f=q.paragraph_format;f.line_spacing=line;f.space_after=Pt(gap);f.widow_control=False
 r=q.add_run(str(t));r.bold=b;r.font.size=Pt(size);r.font.name=font;r.font.color.rgb=RGBColor(0,0,0)
 return q
def para(t,*args):return fmt(d.add_paragraph(),t,*args)
def center(t,z=14,g=8):return para(t,z,True,1,1.,g)
def p(t):
 q=para(t,12,False,3,1.22,8)
 if q._p.getprevious() is not None and q._p.getprevious().tag==qn('w:tbl'):q.paragraph_format.space_before=Pt(7)
 return q
def h(t):
 q=para(t,12,True,0,1.1,6)
 if q._p.getprevious() is not None and q._p.getprevious().tag==qn('w:tbl'):q.paragraph_format.space_before=Pt(7)
 return q
def code(t,z=10):return para(textwrap.dedent(t).strip('\n'),z,False,0,1.12 if z>10 else 1.05,6,'Consolas')
def pic(n,caption,w=157):
 q=para('',1,False,1);q.add_run().add_picture(n+'.png',width=Mm(w))
 para(caption,10.5,True,1,1.,8)
def table(widths,rows,z=10.5,height=0,cover=False,num=False):
 t=d.add_table(rows=0,cols=len(widths));t.autofit=False;t.alignment=1
 for c,w in zip(t.columns,widths):c.width=Mm(w)
 b=node(t._tbl.tblPr,'tblBorders')
 for k in ['top','bottom','left','right','insideH','insideV']:node(b,k,val='single',sz=5,color='000000')
 for i,row in enumerate(rows):
  r=t.add_row();r.height=Pt(height[i] if isinstance(height,list) else height)
  for j,(c,w,v) in enumerate(zip(r.cells,widths,row)):
   c.width=Mm(w);c.vertical_alignment=1
   q=fmt(c.paragraphs[0],v,z,j==1 if cover else i==0,1 if not cover and (i==0 or num and j!=1) else 0,1.,2 if cover else 4)
   q.paragraph_format.space_before=Pt(2 if cover else 4)
   if not i and not cover:node(c._tc.get_or_add_tcPr(),'shd',fill='DEEAF6')
 return t
def section(roman):
 d.add_section()
 s=d.sections[-1];node(s._sectPr,'pgNumType',fmt='lowerRoman' if roman else 'decimal',start=1)
 for obj,top in [(s.header,True),(s.footer,False)]:
  obj.is_linked_to_previous=False
  q=fmt(obj.paragraphs[0],'Whale Optimization Algorithm vs Grey Wolf Optimizer: A Comparative Study' if top else 'Department of Machine Learning\t',10)
  node(node(q._p.get_or_add_pPr(),'pBdr'),'bottom' if top else 'top',val='single',sz=6,space=4,color='000000')
  if not top:
   q.style=d.styles['Normal']
   q.paragraph_format.tab_stops.add_tab_stop(Mm(159),WD_TAB_ALIGNMENT.RIGHT)
   node(q._p,'fldSimple',instr=' PAGE ')
titles='Title and Problem Context|Objectives and Research Question|Problem Formulation and Data|Selected Algorithms and Natural Inspiration|Experimental Design and Simulation Setup|Implementation / Simulation|Results and Data Visualization|Comparative Analysis and Justification|Conclusion|Team Plan and Contribution|Learning Outcomes and SDG Mapped|Ethics, Sustainability, and Real-World Relevance|References'.split('|')
page=0
def nextpage(t):
 global page
 page+=1
 q=h(t);q.paragraph_format.page_break_before=True
def ch(i):
 global page
 page+=1
 q=para('Chapter '+str(i),14,True,0,1.,6);q.paragraph_format.page_break_before=i>1
 center(titles[i-1].upper(),14,12)
 toc.rows[i+2].cells[2].paragraphs[0].runs[0].text=str(page)
center('B. M. S. COLLEGE OF ENGINEERING',18,3)
center('(Autonomous Institute, Affiliated to VTU, Belagavi)',10.5,2)
center('Post Box No. 1908, Bull Temple Road, Bengaluru – 560 019',10.5,6)
center('DEPARTMENT OF MACHINE LEARNING',17,5)
center('Academic Year: 2026–2027 (Session: Sept 2026 – Dec 2026)',11,4)
center('',1,4).add_run().add_picture('logo.jpg',height=Mm(31))
center('Nature Inspired Computing\n(24AM5PCNIC)',17,12)
center('ALTERNATIVE ASSESSMENT TOOL (AAT)',14,7)
center('Comparative Analysis of Whale Optimization Algorithm and Grey Wolf Optimizer',17,5).runs[0].italic=True
center('Submitted by',11,4)
table([43,116],[['Student Name:','Dhruv Umesh Kunder\nIshita Jammula\nJayshree Kumari'],['USN:','1BF24AI059\n1BF24AI075\n1BF24AI077'],['Date:','12-12-2026'],['Semester & Section:','5 B'],['Student Signature:','']],11,[43,43,19,19,46],True)
center('Valuation Report (to be filled by the faculty)',11,4).paragraph_format.space_before=Pt(10)
table([36,88],[['Score:',''],['Faculty In-charge:','Prof. Varsha R'],['Faculty Signature:\nwith date','']],11,[19,19,41],True)
section(True)
center('ABSTRACT',14,16)
p('Population-based optimization is useful when a design can be evaluated through simulation but its derivatives are unavailable. A practical difficulty is deciding which search method to use when evaluations are limited. This study compares the Whale Optimization Algorithm (WOA) and Grey Wolf Optimizer (GWO) on four continuous minimization problems. Sphere measures contraction towards a single optimum. Rastrigin and Ackley introduce competing local minima, while Rosenbrock requires coordinated movement along a curved valley.')
p('The Python implementations use different sources of guidance. WOA alternates between a stored best solution, a randomly chosen peer and a spiral movement. GWO combines proposals from the three best members of the current population. To isolate the effect of these rules, each algorithm started from the same population of 30 candidates in 30 dimensions for each of 30 paired seeds. Both completed 500 updates. Direct counting confirmed 15,030 objective evaluations per run, including initialization.')
p('GWO returned lower median fitness on all four original problems. It reached an absolute error of at most 10⁻⁶ in every run on Sphere, Rastrigin and Ackley. WOA reached this threshold in none of the baseline runs. Neither method solved Rosenbrock to that tolerance. Its median fitness was 27.21 for GWO and 27.95 for WOA, although WOA produced the best individual result. Paired signed-rank tests supported a difference on all four functions after Holm correction at the 5% level. WOA took less time on average on every baseline function.')
p('Moving the optimum within the same bounds changed the comparison. WOA achieved lower median errors on three shifted problems, including Sphere, where its median was approximately 9.80 against 3,200.47 for GWO. This reversal limits the recommendation of GWO to problems resembling the original suite. The experiment also illustrates why a useful comparison must distinguish the best value encountered during search from the value returned at termination, and why a short runtime alone cannot establish solution quality.')
p('The secondary trials also show that increasing the population changes the number of objective calls. Recording that cost alongside the score helps distinguish improvements obtained with more computation from those observed at a fixed allowance.')
h('Keywords')
p('Swarm intelligence, continuous optimization, paired experiments, convergence, sensitivity to translation.')
q=center('TABLE OF CONTENTS',14,16);q.paragraph_format.page_break_before=True
toc=table([21,114,25],[['Ch. No.','Title','Page No.'],['','Abstract','i'],['','Table of Contents','ii']]+[[i+1,t,'0'] for i,t in enumerate(titles)],11.5,37,num=True)
section(False)
ch(1)
h('1.1 Project title')
p('Comparative Analysis of Whale Optimization Algorithm and Grey Wolf Optimizer for Bounded Continuous Minimization.')
h('1.2 Application domain and context')
p('Consider a simulation that evaluates a controller using a vector of adjustable gains. One simulation returns a scalar tracking error. A designer can compare two settings directly, yet the simulator may expose no information about the slope of that error. Trying every combination soon becomes impractical. Even ten choices for each of thirty variables would produce 10³⁰ combinations.')
p('Population methods spend a limited number of evaluations on groups of candidate settings. The results guide subsequent samples. A method that quickly locates a promising region can still fail if every candidate moves into the same poor basin. Conversely, a method that continues to sample distant regions may leave too few evaluations for precise adjustment.')
h('1.3 Problem statement')
p('Given a deterministic objective, a dimension and a lower and upper limit for each coordinate, the task is to return a feasible vector with the smallest attainable objective value within a fixed evaluation allowance. The observable outputs are the returned vector, its score, elapsed time and a history of population performance. Repeated runs quantify how strongly the answer depends on the initial sample and later random choices.')
p('Standard test functions provide a known answer for checking this process [3]. A large error can then be distinguished from uncertainty about the true optimum. The controller example motivates the formulation. All measurements in this report come from mathematical functions, without physical equipment or training data.')
h('1.4 Nature-inspired basis')
p('The whale model represents prey encirclement and bubble-net feeding through changes in distance and direction around a reference point [1]. The wolf model represents coordinated pursuit through three ranked positions [2]. These abstractions raise a concrete question. Does combining several guides improve reliability when every additional trial consumes the same evaluation budget?')
ch(2)
h('2.1 Measurable objectives')
p('The first objective is to implement two reproducible search procedures behind a common objective interface. Each procedure must respect the supplied bounds, return a position whose measured score equals its reported fitness and produce one history entry for every evaluated population. These checks establish that a plotted improvement corresponds to an evaluated solution.')
p('The second objective is to compare typical performance with the range of possible outcomes. Thirty paired runs provide a distribution of final values for each method. A single successful seed may demonstrate what is possible, but the median and the proportion reaching a target better describe what a student can expect on repeating the exercise.')
p('The third objective is to identify when an apparent advantage changes. The supplementary comparisons move the optimum, vary the number of coordinates and vary the population separately. Each comparison keeps the other settings fixed so that its interpretation remains specific.')
h('2.2 Research question')
p('Under an equal number of objective evaluations and identical initial populations, which implementation returns lower and more consistent errors on the four benchmark functions? How does this choice change when the optimum moves away from its original location?')
p('A related question concerns speed. An algorithm may require fewer iterations to enter a useful region while spending more time on each update. Histories measure progress in iterations and the timer measures elapsed seconds. Both are needed when the objective itself is inexpensive.')
h('2.3 Success criteria and decision rule')
p('The primary comparison uses the lower median returned error on each function. A paired two-sided test with a family significance level of 0.05 assesses the consistency of the observed differences. The interquartile range, target attainment and elapsed time qualify the recommendation. Results on different objective scales are kept separate.')
p('A run succeeds when |f(x) − f*| ≤ 10⁻⁶. This common numerical threshold allows small floating-point residuals near zero while demanding substantially finer accuracy than a unit error. It is a coursework criterion. A real controller would require an application-specific tolerance expressed in physical units.')
ch(3)
table([51,109],[['Item','Description'],['Decision variables','A real vector x with coordinates xᵢ, i = 1, …, D with D = 30 in the baseline.'],['Objective functions','Minimize f(x) separately for each function below.'],['Constraints and bounds','Every coordinate lies in [L, U]. Clip a proposed coordinate to the nearest endpoint if it leaves the interval.'],['Dataset or benchmark','Four analytic functions evaluated directly in NumPy. Each run generates 501 populations of 30 vectors.'],['Reference solution','All minima have value zero. Rosenbrock uses the all-ones vector. The other three use the zero vector.'],['Assumptions and limitations','Scores are deterministic and unconstrained within the box. No observations are missing and no scaling is applied.']],11)
h('3.1 Mathematical specification')
p('Let xᵢ denote coordinate i. Unless indicated otherwise, sums extend from i = 1 to D. Define m = Σxᵢ²/D and c = Σcos(2πxᵢ)/D. The exponential uses base e and angular arguments use radians. The bounds below follow the project implementation.')
table([33,36,91],[['Function','Interval','Objective to minimize'],['Sphere','[−100, 100]','Σxᵢ²'],['Rastrigin','[−5.12, 5.12]','10D + Σ[xᵢ² − 10 cos(2πxᵢ)]'],['Rosenbrock','[−5, 10]','Σ[100(xᵢ₊₁ − xᵢ²)² + (xᵢ − 1)²] for i = 1, …, D − 1'],['Ackley','[−32, 32]','−20 exp(−0.2√m) − exp(c) + 20 + e']],11)
h('3.2 Reference checks')
p('At zero, the cosine terms in Rastrigin cancel the additive constant. Ackley gives m = 0 and c = 1, so both exponential terms cancel their respective constants up to rounding. Setting every Rosenbrock coordinate to one removes both penalties. These substitutions allow direct tests before running either optimizer.')
p('A zero vector on Rosenbrock instead scores D − 1, or 29 in the baseline. This is a useful comparison point when an algorithm appears to converge rapidly to a value near 28. It has reduced the initial error substantially while making limited progress towards the known solution.')
nextpage('3.3 Geometry of the benchmark functions')
pic('land','Figure 1. Two-dimensional objectives shown as log₁₀(1 + f). Stars mark the minima.')
p('The diagrams evaluate each function with two free coordinates over a restricted viewing window. The colour scale is specific to each panel. Taking the logarithm after adding one displays small variations near a zero minimum alongside the large values on Rosenbrock’s outer slopes. The simulations use the original untransformed scores.')
h('Separability and local structure')
p('On Sphere, improving any one coordinate without changing the others reduces the sum of squares whenever that coordinate moves closer to zero. Rastrigin is also separable, yet the periodic penalty creates many local basins. A short step towards zero can initially increase the score. The repeated pattern therefore tests whether a population can leave a locally attractive region.')
h('Coupling and plateaus')
p('Rosenbrock penalizes departure from xᵢ₊₁ = xᵢ². Moving one coordinate can improve one pair while worsening the next. Ackley combines a radial term with an average cosine term. Far from the origin the radial exponential becomes small and substantial movement can yield little reduction in fitness. These differences help interpret the shape of the convergence curves.')
ch(4)
table([40,60,60],[['Aspect','Whale Optimization Algorithm','Grey Wolf Optimizer'],['Natural inspiration','Bubble-net feeding and prey encirclement [1].','Coordinated pursuit under a hunting hierarchy [2].'],['Core principle','Choose a guide or spiral around the stored best.','Average three proposals guided by current leaders.'],['Main steps','Sample, evaluate, move, clip and retain improvements.','Sample, rank, average, clip and rank again.'],['Pseudocode and flow','Algorithm 1 and Figure 2.','Algorithm 2 and Figure 3.'],['Chosen parameters','N = 30, T = 500, spiral constant b = 1, switch at 0.5.','N = 30, T = 500, three leaders with equal weights.'],['Stopping condition','Complete T updates.','Evaluate the last updated pack after T moves.'],['Strengths and limits','A strong solution is retained. Peer moves can delay refinement.','Several guides reduce reliance on one candidate. They may cluster together.']],11)
h('4.1 Translating behaviour into movement')
p('A guide represents a promising point in a numerical space. In WOA the guide may be an earlier solution no longer present in the current population. A shrinking displacement can refine that point. Selecting a peer introduces a different reference and permits movement into regions that the stored solution alone would rarely suggest.')
p('GWO gives three candidates different ranks but equal weight in the final average. If the leaders occupy separate basins, their average can fall between them. This may cancel opposing errors around a central optimum. It can also produce a point on a ridge between two promising regions.')
h('4.2 Exploration and exploitation')
p('Both implementations reduce a coefficient over time. Large early displacements support exploration, while smaller late displacements generally favour exploitation. The whale implementation uses the length of an entire coefficient vector as a decision criterion. The wolf implementation applies each coefficient directly. Consequently, the same nominal starting range does not imply the same duration of exploration.')
ch(5)
table([53,107],[['Setting','Value and justification'],['Language and libraries','Python 3.12.10, NumPy 2.5.4, pandas 3.1.1, SciPy 1.18.1 and Matplotlib 3.11.2. Streamlit provides the interface.'],['Execution environment','Windows 11, build 26300. Intel Xeon 636, 24 logical processors visible. One worker for baseline timing.'],['Input cases','Sphere, Rastrigin, Rosenbrock and Ackley, each in 30 dimensions with its own bounds.'],['Population size','30 uniformly sampled candidates per method. This retains the project configuration.'],['Iteration and call budget','500 updates plus the initial population. A wrapper counts objective calls inside each optimizer.'],['Seeds and repetitions','30 paired trials per function, seeds 42 through 71. Each optimizer receives a fresh generator.'],['Fairness controls','Identical starting arrays checked element by element. The first method alternates with seed parity.'],['Metrics','Returned fitness, running minimum, spread, elapsed seconds, evaluations and fraction within tolerance.']],11)
h('5.1 Counting the computational budget')
p('Each evaluation wrapper increments a counter once per candidate, including repeated coordinates. The first population costs N calls. Every update costs another N calls because all candidates are evaluated. For N = 30 and T = 500 the expected count is N(T + 1) = 15,030. The observed count matched this value in every baseline run. A second equal-call experiment would repeat the same comparison.')
p('For this design, a single pair costs 30,060 calls. The 120 baseline pairs therefore use 3,607,200 objective evaluations. Separate checks of the returned vectors are outside this total and outside the timed region.')
h('5.2 Timing protocol')
p('The timer starts immediately before optimize() and ends when it returns. It includes population generation, objective calls and history storage. It excludes object construction, validation, plotting and file output. WOA ran first on the 15 even seeds and GWO on the 15 odd seeds. This balances order effects without eliminating variation from the operating system.')
nextpage('5.3 Repeated trials and summary measures')
p('A trial pairs two runs by function and seed. The initial vectors agree exactly, but the two methods draw different numbers of random values after initialization. Pairing controls the starting sample without forcing the subsequent trajectories to agree. Each run starts with a fresh object so that no previous leaders survive.')
table([46,114],[['Measure','Calculation and interpretation'],['Best and worst','Minimum and maximum returned score among 30 trials. Both refer to run endpoints.'],['Mean and median','Arithmetic average and midpoint of the 15th and 16th ordered scores. The median limits the influence of one unusually poor run.'],['Sample deviation','Square root of the sum of squared deviations from the mean divided by 29.'],['Interquartile range','75th minus 25th percentile, using linear interpolation between ordered observations.'],['Time and success','Mean and median wall time in seconds. Success rate equals the number within 10⁻⁶ of zero divided by 30.'],['Convergence','For each run take the lowest observed score through iteration t, then average these minima over seeds.']],11)
h('5.4 Controlled changes to the baseline')
p('For the translation check, the evaluator computes f(x − s). Odd coordinates of s equal −0.2(U − L) and even coordinates equal +0.2(U − L), numbering from one. The optimum moves to x* + s. The bounds and starting samples stay fixed. For example, Sphere now has target coordinates alternating between −40 and 40. All translated targets were checked for feasibility and near-zero fitness.')
p('Separate trials change D to 10 or 50 with N fixed, then change N to 20 or 50 with D fixed. Each configuration repeats the original 30 seeds and 500 updates. Five supplementary settings across four functions and two methods contribute 1,200 runs in addition to 240 baseline runs. Eight workers process the supplementary trials, so only serial baseline times support speed comparisons.')
p('These checks examine sensitivity to the representation and available resources. They do not select parameters for a second baseline. The four original comparisons form the entire family of formal statistical tests.')
ch(6)
h('6.1 Whale Optimization Algorithm implementation')
p('The WOA class evaluates a uniform population and copies the lowest-scoring position into a separate record B. Each update reads the old population and writes a new array. This ensures that a sampled peer always belongs to the same generation as the moving whale.')
h('Mathematical working principle')
p('At update t, a = 2 − 2t/T. Independent uniform vectors r₁ and r₂ give A = 2ar₁ − a and C = 2r₂. With reference R, the proposed vector is R − A ⊙ |C ⊙ R − X|. Here ⊙ denotes coordinatewise multiplication. The Euclidean norm of A chooses between B and a peer when p < 0.5.')
p('Otherwise the proposal is B + |B − X| ⊙ exp(bℓ) ⊙ cos(2πℓ), with independent components of ℓ uniform on [−1, 1]. The cosine changes the side of the guide and the exponential changes the step length.')
pic('whale','Figure 2. WOA update cycle. The three movement branches apply to individual whales.',139)
nextpage('Algorithm 1. Whale Optimization Algorithm')
code("""INPUT  f, dimension D, bounds L and U, population N, limit T, seed
OUTPUT stored best position B, score F and history H
Initialize generator, draw X uniformly in [L,U] and set b ← 1
Evaluate f for all rows of X
B ← copy of lowest-scoring row, F ← f(B) from scores, H ← [F]
FOR t ← 1 TO T
    a ← 2 − 2t/T
    FOR i ← 1 TO N
        Draw independent vectors r₁, r₂ and scalar p in [0,1)
        A ← 2a r₁ − a, C ← 2r₂
        IF p < 0.5 AND ‖A‖₂ < 1 THEN
            Yᵢ ← B − A ⊙ |C ⊙ B − Xᵢ|
        ELSE IF p < 0.5 THEN
            R ← uniformly sampled row of X
            Yᵢ ← R − A ⊙ |C ⊙ R − Xᵢ|
        ELSE
            Draw vector ℓ uniformly in [−1,1]
            Yᵢ ← B + |B − Xᵢ| ⊙ exp(bℓ) ⊙ cos(2πℓ)
        END IF
    END FOR
    X ← clip(Y,L,U)
    Evaluate each row once and let j index the smallest score
    IF score[j] < F THEN
        B ← copy(Xⱼ), F ← score[j]
    END IF
    Append F to H and save a copy of X
END FOR
RETURN B, F, H""",10.5)
h('Reading the decision rule')
p('A single probability draw controls the first split for a whale. Only the non-spiral branch tests the norm. If p is below 0.5 and the norm equals one, the peer branch applies. The peer index is drawn from the complete population, so the whale itself can be selected.')
p('The comparison with the stored score occurs once after all proposals are evaluated. A tie leaves the previous position unchanged. This rule allows the population to explore a region with temporarily worse fitness while preserving the best evaluated answer.')
h('Final iteration')
p('At t = T the coefficient A vanishes. Every non-spiral proposal then equals the stored best, while a spiral proposal can still differ from it. The final evaluation remains necessary because a spiral move may improve the incumbent.')
def source(file,start,end):
 lines=Path('project/'+file+'.py').read_text(encoding='utf8').splitlines()
 code('\n'.join(x.rstrip() for x in lines[start-1:end] if x.strip() and not x.strip().startswith('#')),9.5)
nextpage('6.1.1 Source excerpt from woa.py')
source('woa',168,209)
h('Position updates and parameter choices')
p('The helper methods implement the distance and spiral equations above. The new_positions array prevents an early update from changing a later peer choice. Clipping occurs before evaluation. The best position is copied so that subsequent array operations cannot overwrite it.')
p('The switch at 0.5 gives the spiral and non-spiral branches equal probability. The fixed value b = 1 retains the original spiral scale. For independent components uniform on [−a, a], the expected squared norm is Da²/3. At D = 30 and a = 1 this equals 10. The norm threshold therefore makes direct encirclement comparatively uncommon at that stage. This calculation concerns the coefficient distribution, not a count of observed moves.')
h('Verification and correctness')
p('Every recorded population stayed inside its bounds. Each WOA history contained 501 values and never increased. Re-evaluating the returned position reproduced the saved score. These checks test preservation of the incumbent and agreement between the recorded answer and the objective.')
nextpage('6.2 Grey Wolf Optimizer implementation')
p('The GWO class samples a uniform pack and ranks its members by ascending fitness. Alpha, beta and delta are copies of the three leading positions. Each wolf moves using the same three guides during an update. The next evaluation replaces all three ranks, even when a previous leader had a better score.')
h('Mathematical working principle')
p('For update index t = 0, …, T − 1, set a = 2 − 2t/T. For each leader Lⱼ draw independent coefficient vectors Aⱼ = 2ar₁ − a and Cⱼ = 2r₂. A wolf at X receives the proposal Yⱼ = Lⱼ − Aⱼ ⊙ |Cⱼ ⊙ Lⱼ − X|. The updated position is the coordinatewise average (Y₁ + Y₂ + Y₃)/3.')
p('The last update uses a = 0.004 for T = 500. A final evaluation ranks the resulting pack. Omitting this step would report leaders from the previous generation and leave 30 moved candidates unscored.')
pic('wolf','Figure 3. GWO cycle with one ranking per evaluated population.',143)
nextpage('Algorithm 2. Grey Wolf Optimizer')
code("""INPUT  f, dimension D, bounds L and U, pack size N ≥ 3, T, seed
OUTPUT final alpha position, alpha score and history H
Initialize generator, sample X uniformly in [L,U], H ← empty
FOR t ← 0 TO T
    Set alpha, beta and delta scores to +∞
    FOR i ← 1 TO N
        v ← f(Xᵢ)
        IF v < alpha score THEN
            delta ← beta, beta ← alpha, alpha ← (v, copy(Xᵢ))
        ELSE IF v < beta score THEN
            delta ← beta, beta ← (v, copy(Xᵢ))
        ELSE IF v < delta score THEN
            delta ← (v, copy(Xᵢ))
        ELSE
            Keep the three ranks unchanged
        END IF
    END FOR
    Append alpha score to H and save a copy of X
    IF t < T THEN
        a ← 2 − 2t/T
        FOR i ← 1 TO N
            FOR j ← 1 TO 3 over alpha, beta and delta
                Draw fresh independent uniform vectors r₁ and r₂
                A ← 2a r₁ − a, C ← 2r₂
                Yⱼ ← Lⱼ − A ⊙ |C ⊙ Lⱼ − Xᵢ|
            END FOR
            Xᵢ ← (Y₁ + Y₂ + Y₃)/3
        END FOR
        X ← clip(X,L,U)
    END IF
END FOR
RETURN alpha position, alpha score, H""",10.5)
h('Termination and subsequent evaluation')
p('The loop includes generation zero and the final ranking. In the Python method the last ranking is written separately after T updates. Both forms evaluate the same populations in the same order. A rank assignment copies the score and position together. Strict comparisons permit equal scores to occupy successive ranks when different wolves reach identical fitness.')
h('Why ranking is repeated')
p('The previous alpha also moves. If all wolves move away from a good point, the next alpha score rises. The history therefore records what the current pack can return. An additional running minimum preserves the earlier discovery for the convergence comparison.')
nextpage('6.2.1 Source excerpts from gwo.py')
source('gwo',49,79)
h('Position update in update_positions')
source('gwo',105,119)
h('Leader ranking and position updates')
p('When a new alpha enters, the previous beta moves to delta before alpha moves to beta. Reversing those assignments would duplicate a leader. The first two proposals use the same formula as X3 with independent draws for alpha and beta. Copies of the leaders allow the pack array to be updated in place.')
h('Parameters and verification')
p('Equal weights retain the contribution of all three guides. Reducing a gradually limits late displacement. Each run returned a feasible alpha whose independently evaluated score matched the last history entry. All baseline GWO histories contained at least one increase. This is consistent with resetting the leader scores at each ranking and motivates the separate running minimum used in the plots.')
nextpage('6.3 Common evaluation procedure')
p('The benchmark registry supplies a callable, coordinate limits and a reference solution. For each seed the runner instantiates both classes with those limits and compares their saved initial arrays. All subsequent proposals pass through coordinate clipping. A point on a boundary remains eligible for ranking. No penalty term or early stopping criterion changes the budget.')
p('The runner records both the native endpoint and the minimum of the 501 history values. For a history h, the plotted series is m(t) = min{h(0), …, h(t)}. The calculation takes place before aggregation. Taking the minimum of an average curve instead would combine different seeds before deciding when an improvement occurred.')
pic('dashboard','Figure 4. Local Streamlit dashboard after a 30-run Sphere comparison.',153)
p('The dashboard provides an independent check of the baseline settings. Its Sphere mean fitness values agree with the experiment files. The interface runs methods in a fixed order, so its displayed times describe that session only. Chapter 7 uses the alternating-order measurements. The animation tabs illustrate prerecorded two-dimensional motion and do not supply the 30-dimensional results.')
p('The analysis groups records by configuration, function and method. Seed identifiers link the paired observations. Full-precision CSV values enter the tests before numbers are rounded for display.')
ch(7)
h('7.1 Baseline fitness across 30 paired runs')
a=pd.read_csv('summary.csv').set_index(['case','function','algorithm'])
b=pd.read_csv('baseline.csv')
names=['Sphere','Rastrigin','Rosenbrock','Ackley'];alg=['WOA','GWO']
def num(x):return f'{x:.4g}'.replace('e-0','e-')
def rows(fields):return [[n,k,*[num(a.loc['Base',n,k][f]) for f in fields.split()]] for n in names for k in alg]
table([30,19,22,22,22,23,22],[['Function','Model','Best','Worst','Mean','Median','SD']]+rows('low high avg med sd'),10)
p('Lower scores indicate better solutions. Each row summarizes the score returned at termination. Scientific notation such as 7.471e-31 denotes 7.471 × 10⁻³¹. Exact zeros in the CSV remain zero. SD is the sample standard deviation.')
h('7.1.1 Paired observations on Rosenbrock')
x=b[b.function=='Rosenbrock'].pivot(index='seed',columns='algorithm',values='final')
r=[['Run / seed','WOA result','GWO result','Notes']]
for i in range(3):
 v=x.iloc[i];r.append([f'{i+1} / {42+i}',num(v.WOA),num(v.GWO),('WOA' if v.WOA<v.GWO else 'GWO')+' lower'])
for label,j,k,notes in [('Mean / median','avg','med','All 30 pairs'),('SD / IQR','sd','iqr','Run dispersion')]:
 r.append([label,*[' / '.join(num(a.loc['Base','Rosenbrock',m][f]) for f in [j,k]) for m in alg],notes])
table([36,42,42,40],r,11)
p('The first three pairs illustrate how trial numbers map to seeds. All 30 pairs contribute to the summary rows. The WOA mean exceeds its median because one run ended above 100. Its middle half spans less than one fitness unit, a distinction that would be lost if variability were described by SD alone.')
h('7.1.2 Reading the figures')
p('Blue denotes WOA and orange denotes GWO. Lines show the arithmetic mean of running minima. Shading covers the 25th to 75th percentiles, not a confidence interval. Boxes show the middle half of returned values and points show individual runs. Logarithmic axes use a linear interval near zero on Rastrigin to preserve exact zeros.')
texts=[
('A single basin','The mean initial score was approximately 67,957 for both methods. After 100 updates GWO had reduced the mean running minimum to 2.52 × 10⁻⁸. WOA still averaged about 17,522. The separation appears early, before either method exhausts the evaluation budget.','The narrow GWO band reflects consistent contraction on this smooth objective. Combining leaders on opposite sides of the origin can cancel coordinate errors. WOA continues to use random peers while the norm condition fails. This offers a plausible explanation for its more gradual descent, although the experiment did not isolate individual movement rules.','WOA reduced its final mean to 0.0210 and required 0.157 seconds on average against 0.271 seconds for GWO. Even the best WOA run remained above 0.0028. All GWO runs met the target. If a downstream task tolerated an error of 0.06, both methods would have passed on all seeds and the runtime difference would carry greater weight.'),
('Repeated local minima','The starting mean was 432.29. At iteration 100 the running means were approximately 331.71 for WOA and 0.195 for GWO. By iteration 250 the GWO mean was near numerical zero. The overlapping orange observations at termination represent thirty recorded zeros.','Rastrigin rewards both proximity to the central basin and alignment with the periodic minima. Movement guided by several candidates may bring an agent across a separating ridge without requiring a sequence of improving intermediate points. The observed success is specific to the original alignment of the basins with the coordinate system.','WOA endpoints ranged from 31.03 to 191.44 with an interquartile range of 72.28. The spread suggests that different seeds ended in regions of substantially different quality. Its mean runtime of 0.189 seconds was lower than GWO’s 0.300 seconds. At this budget the saving came with no successful WOA runs.'),
('A narrow curved valley','Both methods started near 1.43 million on average. At iteration 100 GWO had already recorded a mean running minimum of 27.70. WOA remained near 98,641 and approached the valley much later. The initial steep decline therefore describes removal of large coupling penalties, with limited information about progress along the valley.','WOA produced the lowest individual endpoint, 25.45, and the highest, 106.99. GWO stayed between 26.23 and 28.75. The smaller difference between the medians is more representative of a typical pair than the difference between the means. GWO’s mean best encountered value was 27.453, slightly below its returned mean of 27.480.','WOA took 0.198 seconds on average and GWO took 0.312 seconds. Neither reached the required tolerance. Agreement among leaders may concentrate the pack near a point that satisfies the coupling terms without satisfying the unit-coordinate target. The ranking supports GWO for consistency but gives little assurance of high accuracy.'),
('A plateau surrounding a central basin','From a shared initial mean of 20.66, GWO reached a mean running minimum of 3.23 × 10⁻⁵ by iteration 100. WOA averaged 19.83 at that point. The WOA band widens as some runs leave the plateau while others remain near their initial scores.','The median WOA endpoint was 19.94, compared with a mean of 13.44 and a best observation of 0.0122. A minority of much smaller scores pulls the average down. Its interquartile range of 19.57 illustrates how differently two runs can finish even with the same algorithm settings.','GWO returned scores near 10⁻¹⁴ on all seeds. Differences at this scale have little practical meaning under a 10⁻⁶ tolerance. Its mean time was 0.310 seconds against 0.200 for WOA. On this original landscape the extra time bought reliable access to the inner basin. The translated experiment checks whether the same pattern persists away from zero.')]
for i,(n,(tt,u,v,w)) in enumerate(zip(names,texts)):
 nextpage(f'7.{i+2} {n} — {tt.lower()}')
 pic(n,f'Figure {5+i}. {n} convergence and distribution of returned scores.')
 h('Progress during search');p(u);p(v)
 h('Reliability and cost');p(w)
 table([33,31,32,32,32],[['Method','IQR','Mean (s)','Median (s)','Success']]+[[k,*[num(a.loc['Base',n,k][f]) for f in ['iqr','time','mid']],str(int(a.loc['Base',n,k].hits))+' / 30'] for k in alg],11,24)
 hist=pd.read_csv('baseline_history.csv')
 h('Mean best-so-far fitness at selected updates')
 table([33,31,32,32,32],[['Method','Initial','100','250','500']]+[[k,*[num(v) for v in hist[(hist.function==n)&(hist.algorithm==k)].iloc[:,4:].cummin(axis=1).mean().iloc[[0,100,250,500]]]] for k in alg],10.5,21)
nextpage('7.6 Computational cost and target attainment')
pic('cost','Figure 9. Serial runtime and percentage reaching an absolute error of 10⁻⁶.')
p('At 15,030 calls per run the two methods spent the same evaluation allowance. Across the four equally sized groups, WOA averaged about 0.186 seconds per run and GWO about 0.298 seconds. The timings include Python and array operations. Generating and combining three proposals per wolf is a plausible source of additional work. No component-level profiling was performed.')
p('The zero-height bars are meaningful. WOA had zero successes across 120 baseline trials. GWO had 90 successes, with all 30 failures on Rosenbrock. Pooling these counts gives a compact description of this suite, but the pooled rate depends directly on which functions were included.')
h('Choosing a cost measure')
p('For an expensive simulator the cost of evaluating candidates may dominate the cost of generating them. Equal evaluation counts then provide a useful first comparison. For inexpensive algebraic functions, update overhead is large enough to change wall time visibly. A fixed-time comparison would allow different numbers of evaluations and would answer a different question.')
nextpage('7.7 Sensitivity to the position of the optimum')
pic('shift','Figure 10. Median fitness before and after translation, with original bounds retained.')
table([40,30,30,30,30],[['Function','WOA base','WOA shift','GWO base','GWO shift']]+[[n,*[num(a.loc[c,n,k].med) for k in alg for c in ['Base','Shift']]] for n in names],10.5)
p('The shifted Sphere result reverses the original ranking. The GWO median rises to approximately 3,200, compared with 9.80 for WOA. Rosenbrock shows a similar reversal. Even WOA’s lower shifted median of 66.36 remains far above the zero optimum. On Rastrigin GWO retains a smaller median, but loses its original sequence of zero endpoints.')
p('Ackley is especially informative because the WOA median improves after translation. A change in location need not make a problem harder for every method. In the distance term |C ⊙ R − X|, translating both R and X by s adds (C − 1) ⊙ s inside the absolute value. Relative movement can therefore change even when the objective has the same shape.')
p('The fixed box also changes the space available on either side of the solution. One translation cannot separate this boundary effect from the update rule. These results describe sensitivity to the selected displacement.')
nextpage('7.8 Dimension and population sensitivity')
pic('dimension','Figure 11. Median fitness as dimension changes at N = 30.',129)
p('With the same number of evaluations, WOA’s Sphere median rose from 2.29 × 10⁻¹⁸ in ten dimensions to 9.31 in fifty. GWO remained below tolerance on median Sphere performance. On Rosenbrock, WOA led at D = 10 with 5.57 against 7.21, while GWO led at D = 50 with 47.63 against 73.01. The objective itself also contains more terms as D increases.')
pic('population','Figure 12. Median fitness as population changes at D = 30.',129)
p('Populations of 20, 30 and 50 cost 10,020, 15,030 and 25,050 calls respectively. WOA’s Sphere median fell from 0.0424 to 0.00213 between the extremes. Its Rastrigin median first increased and then fell. Larger populations also spend more calls, so this comparison cannot attribute improvement solely to diversity.')
ch(8)
table([35,34,34,57],[['Criterion','WOA','GWO','Interpretation'],['Solution quality','Best single Rosenbrock run','Lower baseline medians','Typical and best-case rankings can differ.'],['Convergence','Later improvement','Early reduction','At 100 updates GWO had a lower mean running minimum on every baseline.'],['Runtime and effort','0.186 s per run','0.298 s per run','Same 15,030 calls. WOA used less wall time.'],['Stability','Large Ackley spread','Smaller baseline IQRs','The contrast is smallest on Rosenbrock.'],['Feasibility and success','All feasible, 0/120 hits','All feasible, 90/120 hits','Clipping ensures bounds. Accuracy is separate.'],['Complexity and sensitivity','Norm test and spiral','Three proposals per wolf','WOA led on three shifted medians. Both depend on coordinates.']],10.5)
h('8.1 Paired statistical comparison')
table([33,23,15,31,31,27],[['Function','G wins','T','Raw p','Holm p','Effect']]+[[v.function,v.Gwins,int(v.T),num(v.p),num(v.Holm),num(v.effect)] for v in pd.read_csv('tests.csv').itertuples()],10.5)
p('For each seed define Δ = GWO − WOA. The two-sided Wilcoxon signed-rank test [4] ranks |Δ| after discarding zeros, assigning average ranks to ties. All 30 differences per function were nonzero. T is the smaller positive or negative rank sum. The exact tail probability uses the distribution of rank sums under independent random signs. Holm adjustment [5] controls the family error rate at 0.05 across four tests.')
p('The matched rank-biserial effect is (R⁺ − R⁻)/(R⁺ + R⁻), where R⁺ and R⁻ are the two rank sums. Negative values favour GWO. All adjusted probabilities fall below 0.05 under the signed-rank assumptions. The Rosenbrock effect is weaker, with 21 GWO wins and nine WOA wins. A significant difference does not imply either method reached the optimum.')
p('For Rosenbrock the smaller rank sum is 120 out of 465. The effect is therefore (120 − 345)/465, or −0.484. The other functions have a rank sum of zero for WOA wins. Their equal effects identify a common direction of improvement despite very different numerical scales.')
nextpage('8.2 Interpreting the evidence')
pic('quality','Figure 13. Mean and median returned fitness for the original functions.')
p('For Sphere, the choice of summary measure leaves the ranking unchanged by many orders of magnitude. For Ackley the WOA median is considerably worse than its mean. For Rosenbrock the difference between the two methods narrows when the median replaces the mean. A recommendation based only on average fitness would hide the extent to which a small number of runs affect these results.')
h('8.3 Limitations and threats to validity')
p('The signed-rank interpretation assumes independent pairs across seeds and symmetry of paired differences under the null. Skewed endpoints, especially the extreme WOA Rosenbrock score, warrant caution. The median paired Rosenbrock difference is approximately −0.518. It differs from the difference of marginal medians because the seeds are matched before taking the median.')
p('Three original targets lie at the centre of symmetric boxes. The translation exercise demonstrates that this design can favour a particular movement rule. Thirty repetitions measure variation within a function. They do not turn four functions into a representative sample of all engineering tasks.')
h('8.4 Recommendation and possible improvement')
p('Select GWO for target attainment on the original suite. For a displaced target, first test both methods on representative instances. A useful extension would repeat several translations and rotations at fixed evaluation counts, recording time to first acceptable solution and retaining unsuccessful runs in the analysis.')
ch(9)
p('This exercise compared two ways of using population information to minimize a bounded objective. The whale implementation retains one successful position while continuing to explore through peer and spiral movements. The wolf implementation repeatedly combines three current leaders. Both can reduce an objective without derivatives, yet their records of progress have different meanings. Inspecting these records was essential to interpreting the experiment.')
p('The paired design placed each method at the same starting positions and gave it the same number of objective evaluations. The initial population accounted for thirty calls that would have been missed by counting only the five hundred updates. Recording these calls also established that the difference in elapsed time arose within equal evaluation budgets. WOA took less time on all four original problems.')
p('For the stated objective of obtaining a reliable low error within that budget, GWO is the better choice on the original suite. It reached the numerical target in 90 of 120 runs and returned lower medians on every function. The evidence is strongest on the three problems centred at zero. On the curved Rosenbrock valley, a fast reduction in error was followed by very little improvement relative to the distance still remaining to the optimum.')
p('The displaced problems qualify that recommendation. WOA had the smaller median in three of four translated cases. Even a smooth function changed the order of the methods when its target moved. This result matters for applications because the numerical origin often depends on an arbitrary choice of units or reference values. A design parameter equal to zero need not correspond to a desirable operating point.')
p('The exercise also shows the value of reading a nature-inspired model as a set of mathematical operations. An average can cancel opposing errors, a stored position can preserve a rare improvement and a vector norm can change a decision as dimension grows. These properties can be examined directly in the code and related to observed behaviour without assuming that the biological analogy guarantees good performance.')
p('A practical decision should therefore begin with an acceptable error, an evaluation allowance and a representative set of conditions. Repeated trials can then establish whether the extra time spent on a more complex update is worthwhile. The present evidence supports a conditional choice between the two implementations and leaves performance on noisy or constrained applications open.')
ch(10)
p('The plan covers one week. Day numbers indicate intended working periods. The project records identify responsibilities and completed outputs but do not establish the calendar dates on which individual milestones were finished.')
table([37,23,25,35,40],[['Task / milestone','Planned date','Actual date','Member(s) responsible','Status / evidence'],['Problem selection and literature review','Day 1','Unrecorded','All members','Scope and bounds defined'],['WOA implementation','Days 2–3','Unrecorded','Jayshree Kumari','Whale updates and animation'],['GWO implementation','Days 2–3','Unrecorded','Ishita Jammula','Leader ranking and animation'],['Benchmark integration','Day 4','Unrecorded','Dhruv Umesh Kunder','Common function registry'],['Simulation and repeated runs','Days 4–5','Unrecorded','All, coordinated by Dhruv','Paired results available'],['Dashboard development','Days 5–6','Unrecorded','Dhruv Umesh Kunder','Streamlit interface'],['Visualization and analysis','Day 6','Unrecorded','All members','Plots and comparison tables'],['Report and presentation preparation','Days 6–7','Unrecorded','All members','Report and speaker notes available']],10.5)
h('10.1 Individual contributions and integration')
p('Jayshree Kumari developed the whale population update, encirclement, exploration and spiral behaviour in woa.py together with the whale animation. Ishita Jammula implemented the wolf population, ranking and three-leader updates in gwo.py and the corresponding animation. Each algorithm has a separate demonstration website.')
p('Dhruv Umesh Kunder integrated the benchmark functions, repeated comparisons and dashboard. The shared interface connects both implementations to the same settings. The joint analysis depends on preserving the function name, seed and algorithm with each result so that a plotted point can be checked against its source trial.')
ch(11)
table([54,44,62],[['Programme outcome','Project evidence','Contribution and justification']]+[["PO"+str(i+1)+" – "+x,y,z] for i,(x,y,z) in enumerate([
('Engineering Knowledge','Chapter 3 equations','Expressed continuous objectives and checked reference solutions.'),
('Problem Analysis','Sections 2.2 and 3.3','Separated local minima, variable coupling and search cost.'),
('Design/Development of Solutions','Algorithms 1 and 2','Implemented two movement rules behind a common interface.'),
('Conduct Investigations of Complex Problems','Sections 5.4 and 7.7','Changed the optimum while holding the starting samples fixed.'),
('Engineering Tool Usage','Figure 4 and CSV logs','Checked interface output against numerical records.'),
('The Engineer and The World','Chapter 12','Identified conditions for responsible use of simulation.'),
('Ethics','Sections 6.3 and 8.3','Distinguished retained scores from current scores and disclosed limits.'),
('Individual and Collaborative Teamwork','Section 10.1','Integrated separately developed algorithm modules.'),
('Communication','Figures 5–9','Used consistent colours, units and distribution plots.'),
('Project Management and Finance','Chapter 10 and Section 5.1','Planned a week of work and quantified computational resources.'),
('Life-Long Learning','Section 8.1','Applied paired ranks and multiple-test correction to new results.')])],10)
h('11.1 Sustainable Development Goals')
p('SDG 9, Industry, Innovation and Infrastructure [6], relates to testing engineering alternatives before committing resources to a prototype. The reusable objective interface supports a controlled comparison of design searches. An actual deployment would require a validated simulator.')
p('SDG 12, Responsible Consumption and Production [6], relates to accounting for computational resources. Counting calls reveals the extra work associated with larger populations. This helps students justify additional evaluations against measured gains without claiming an unmeasured energy saving.')
ch(12)
h('12.1 Data, privacy and attribution')
p('The experiment generates candidate vectors from seeded uniform distributions and evaluates published mathematical functions. It uses no personal observations, customer records or proprietary training data. Student names and university numbers on the assessment cover serve an administrative purpose. A public demonstration should omit those identifiers and use the plots or the dashboard alone.')
p('The original publications establish the sources of the two search ideas [1, 2]. The implementation determines the exact branch conditions and update order. Anyone distributing a modified version should identify those differences, retain applicable software notices and check permission before redistributing third-party material.')
h('12.2 Reproducibility and honest reporting')
p('The seed, function, population, dimension, call count and method identify a run. The stored history permits an independent calculation of the plotted minima. Preserving the original endpoint prevents an earlier, more attractive score from silently replacing the answer actually returned. The translated problems remain visible because they materially change the recommendation.')
p('A dashboard can make small differences appear decisive if a table rounds a near-zero score to zero. Scientific notation and a stated tolerance help readers distinguish numerical precision from a useful change. A failed run also carries information and belongs in the success-rate denominator.')
h('12.3 Environmental and economic implications')
p('Increasing a population from 20 to 50 adds 15,030 evaluations per run at the chosen iteration limit. If an evaluation involves a long simulation, this change can affect electricity use and access to shared machines. Runtime alone cannot determine energy consumption. A credible estimate would need power measurements and a defined system boundary. This is the resource-management connection to SDG 12.')
h('12.4 Real-world relevance')
p('For a design application under SDG 9, the objective should include the operating conditions that users actually face. A controller tuned only for nominal conditions may behave poorly when loads change. A responsible workflow would reserve unseen scenarios, check constraints separately and require engineering review before use. Numerical success on the four test functions provides no certification for a physical system.')
ch(13)
for title,cite,note in [
('Original algorithms','[1] S. Mirjalili and A. Lewis, “The Whale Optimization Algorithm,” Advances in Engineering Software, vol. 95, pp. 51–67, 2016. DOI 10.1016/j.advengsoft.2016.01.008.','The whale movement model supplies the basis for encircling, peer selection and spiral updates in Section 6.1.'),
('','[2] S. Mirjalili, S. M. Mirjalili and A. Lewis, “Grey Wolf Optimizer,” Advances in Engineering Software, vol. 69, pp. 46–61, 2014. DOI 10.1016/j.advengsoft.2013.12.007.','The three-leader model informs the ranking and position equations in Section 6.2.'),
('Benchmark functions','[3] S. Surjanovic and D. Bingham, “Optimization Test Problems,” Virtual Library of Simulation Experiments: Test Functions and Datasets, Simon Fraser University. https://www.sfu.ca/~ssurjano/optimization.html','The function descriptions provide a reference for the landscapes in Figure 1. Chapter 3 gives the bounds actually used.'),
('Statistical methods','[4] F. Wilcoxon, “Individual Comparisons by Ranking Methods,” Biometrics Bulletin, vol. 1, no. 6, pp. 80–83, 1945. DOI 10.2307/3001968.','The paired analysis uses signed ranks of the endpoint differences within seeds.'),
('','[5] S. Holm, “A Simple Sequentially Rejective Multiple Test Procedure,” Scandinavian Journal of Statistics, vol. 6, no. 2, pp. 65–70, 1979.','The four baseline probabilities are adjusted together using the step-down procedure.'),
('Sustainable development','[6] United Nations, Department of Economic and Social Affairs, “The 17 Goals,” Sustainable Development. https://sdgs.un.org/goals','Chapters 11 and 12 apply the descriptions of Goals 9 and 12 to engineering design and computational resource use.')]:
 if title:h(title)
 p(cite);p(note)
print(page)
d.save('NIC_AAT_WOA_vs_GWO_Final.docx')



# finalpass
from docx import Document
from docx.shared import Pt,Mm
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.table import WD_ROW_HEIGHT_RULE
from pathlib import Path
import re
src=Path('NIC_AAT_WOA_vs_GWO_Final.docx')
d=Document(src)
for t in d.tables:
 for shade in t._tbl.xpath('.//w:shd'):shade.set(qn('w:fill'),'FFFFFF')
for t,widths in zip(d.tables,[[108,246],[108,246],[43,320,77]]):
 t.alignment=1
 for j,w in enumerate(widths):
  t.columns[j].width=Pt(w)
  for r in t.rows:r.cells[j].width=Pt(w)
toc=d.tables[2]
for i,row in enumerate(toc.rows):
 row.height=Pt([31,22,23,25,26,25,21,21,25,26,25,26,25,26,25,26][i])
 row.height_rule=WD_ROW_HEIGHT_RULE.EXACTLY
 for j,c in enumerate(row.cells):
  p=c.paragraphs[0];r=p.runs[0]
  if not i:r.text=['CH.\nNO.','TITLE','PAGE NO.'][j]
  elif j==1:r.text={5:'Problem Formulation and data',6:'Selected algorithms and natural inspiration',12:'Team plan and contribution',14:'Ethics, sustainability, and real-world relevance'}.get(i,r.text)
  r.font.size=Pt(11 if i>2 and j==1 else 12)
  pf=p.paragraph_format;pf.space_after=pf.space_before=Pt(0);pf.line_spacing=Pt(14.5)
  if i and j==1:pf.left_indent=Pt(8.5)
for border in toc._tbl.xpath('.//w:tblBorders/*'):border.set(qn('w:sz'),'8')
ps=d.paragraphs
for p in ps:
 if p.text=='ABSTRACT':p.paragraph_format.space_before=Pt(4)
 if p.text=='TABLE OF CONTENTS':
  p.runs[0].font.size=Pt(16);p.paragraph_format.space_before=Pt(52.5);p.paragraph_format.space_after=Pt(26)
 if p.text.startswith('The paired design placed'):
  p.runs[0].text='The paired design gave both methods identical starting positions and the same evaluation budget. Counting the initial population as well as each update prevented an underestimate of the work involved. WOA used less wall time on every original problem, even though both methods evaluated the same number of candidates.'
ps[33].runs[0].text=ps[33].text.split('These abstractions')[0]+'The comparison examines whether combining several guides improves reliability when each trial consumes the same evaluation budget.'
ps[215].runs[0].text=ps[215].text.replace('It reached the numerical target in 90 of 120 runs and returned lower medians on every function.','It reached the target more consistently and returned lower median errors across the suite.')
for i in [91,112,98,118,120]:
 p=ps[i];s=p.text;p.clear()
 for part in re.split(r'(\b(?:INPUT|OUTPUT|FOR|TO|END FOR|IF|ELSE IF|ELSE|THEN|END IF|RETURN|for|in|if|elif|else|def|return)\b)',s):
  r=p.add_run(part);r.font.name='Consolas';r.font.size=Pt(10.5 if i in (91,112) else 10)
  r.bold=bool(re.fullmatch(r'INPUT|OUTPUT|FOR|TO|END FOR|IF|ELSE IF|ELSE|THEN|END IF|RETURN|for|in|if|elif|else|def|return',part))
shape=d.inline_shapes[4]
assert 'dashboard.png' in shape._inline.xml
crop=OxmlElement('a:srcRect')
for k,v in dict(l=1800,r=9400,t=7000,b=24000).items():crop.set(k,str(v))
shape._inline.xpath('.//pic:blipFill')[0].insert(1,crop)
shape.width=Mm(159);shape.height=Mm(159*900*.69/(1240*.888))
d.save(Path('.')/src.name)



# cover95
from pathlib import Path
from docx import Document
from docx.shared import Mm,Pt
import shutil
src=Path('NIC_AAT_WOA_vs_GWO_Final.docx')
d=Document(src);ps=d.paragraphs
for t in d.tables[:2]:
 t.alignment=1
 for j,w in enumerate([42,110]):
  t.columns[j].width=Mm(w)
  for row in t.rows:row.cells[j].width=Mm(w)
 t.rows[-1].height=Pt(50)
abstract=[
'This study compares the Whale Optimization Algorithm (WOA) and Grey Wolf Optimizer (GWO) to determine which method finds more accurate solutions within a fixed evaluation budget. WOA guides its search using the best solution found so far and randomly selected peers, while GWO combines guidance from the three leading members of the current population. Both algorithms were implemented in Python and tested on four continuous minimization problems in 30 dimensions. For each problem, the algorithms started from identical populations of 30 candidates and completed 500 iterations in each of 30 paired trials. The comparison examined final fitness, convergence, variability and execution time.',
'GWO returned lower median errors on all four benchmarks. It reached the target accuracy in every trial on Sphere, Rastrigin and Ackley. Neither algorithm reached the target on Rosenbrock, where WOA produced the best individual solution but GWO gave more consistent results. WOA required less time on average for every benchmark. Moving the optima within the original search bounds changed the ranking, with WOA achieving lower median errors on three of the four shifted problems. These findings favour GWO when reliable accuracy is the priority on the original benchmarks. They also show why the choice of optimizer should account for the location of the optimum and the time available for computation.']
print(sum(len(s.split()) for s in abstract))
ps[12].paragraph_format.space_after=Pt(12)
for p,s in zip(ps[13:15],abstract):
 p.runs[0].text=s;p.paragraph_format.line_spacing=Pt(15);p.paragraph_format.space_after=Pt(7)
for i in [15,16,17,19]:ps[i]._element.getparent().remove(ps[i]._element)
ps[18].runs[0].text='Keywords: ';ps[18].add_run('WOA, GWO, swarm intelligence, convergence, benchmark functions.')
ps[31].runs[0].text=ps[31].text.replace('Standard test functions provide a known answer for checking this process [3].','The benchmark functions described by Surjanovic and Bingham have known minima that provide a reference for checking this process.')
ps[33].runs[0].text=ps[33].text.replace('The whale model represents','In WOA, Mirjalili and Lewis model').replace(' [1]','').replace('The wolf model represents','In GWO, Mirjalili and colleagues model').replace(' [2]','')
d.save(Path('.')/src.name)



# gantt
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(figsize=(7.4,2.35))
fig.subplots_adjust(left=.445,right=.995,top=.855,bottom=.02)
labels=['Problem selection and literature review','WOA implementation','GWO implementation','Benchmark integration','Simulation and repeated runs','Dashboard development','Visualization and analysis','Report and presentation preparation']
ax.set(xlim=(.5,7.5),ylim=(7.5,-.5),yticks=range(8),yticklabels=labels,xticks=range(1,8),xticklabels=['Day '+str(i) for i in range(1,8)])
ax.xaxis.tick_top();ax.tick_params(length=0,labelsize=10.5,pad=6)
for i in range(8):
 ax.axhspan(i-.5,i+.5,color='#edf3f7' if i%2==0 else '#f8fafc')
 ax.axvline(i+.5,color='#c7d5e0',lw=.7)
for i,(a,b,c) in enumerate([(1,1,'274766'),(2,3,'1169bc'),(2,3,'e66b09'),(4,4,'16766e'),(4,5,'16766e'),(5,6,'16766e'),(6,6,'434f86'),(6,7,'434f86')]):
 ax.barh(i,b-a+.86,left=a-.43,height=.65,color='#'+c)
for s in ax.spines.values():s.set_visible(False)
for t in ax.get_xticklabels():t.set_fontweight('bold')
fig.savefig('Planned_schedule.png',dpi=360,bbox_inches='tight',pad_inches=.04)



# captions
from pathlib import Path
import shutil,re
from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
src=Path('NIC_AAT_WOA_vs_GWO_Final.docx')
d=Document(src);ps=d.paragraphs;ts=d.tables
def delete(p):p._element.getparent().remove(p._element)
def write(p,s):
 p.runs[0].text=s
 for r in p.runs[1:]:r.text=''
def simple(p,s,size,bold,align,space=4):
 r=p.add_run(s);r.bold=bold;r.font.name='Times New Roman';r.font.size=Pt(size);r.font.color.rgb=RGBColor(0,0,0)
 p.alignment=align;pf=p.paragraph_format;pf.line_spacing=1.;pf.space_after=Pt(space)
 return p
abstract=[
'This study compares the Whale Optimization Algorithm (WOA) and Grey Wolf Optimizer (GWO) to determine which method finds more accurate and consistent solutions under a fixed evaluation budget. WOA alternates between following a randomly selected peer, approaching the best solution found so far and moving around it in a spiral. GWO combines proposals from the three leading members of the current population.',
'Both algorithms were implemented in Python and evaluated on Sphere, Rastrigin, Rosenbrock and Ackley in 30 dimensions. Each of 30 paired trials began with identical populations of 30 candidates. Both methods completed 500 iterations, using 15,030 objective evaluations per run including initialization. The comparison examined final fitness, convergence, variability and execution time. Paired Wilcoxon signed-rank tests with Holm correction assessed differences in the returned scores.',
'GWO achieved lower median errors on all four benchmarks and reached the target accuracy in every trial on Sphere, Rastrigin and Ackley. Neither method reached the target on Rosenbrock. WOA produced the best individual solution on this function, while GWO returned more consistent results. WOA required less time on average on every benchmark.',
'Sensitivity tests examined the effects of moving the optimum, changing the dimension and varying the population size. WOA achieved lower median errors on three of the four shifted problems. Increasing the population also raised the evaluation cost without consistently improving accuracy. GWO is therefore the stronger choice for reliable accuracy on the original suite. The reversal on shifted problems shows why the location of the optimum matters when selecting a method for a new application.']
print('Abstract',len(' '.join(abstract).split()))
for i,s in enumerate(abstract):
 p=ps[13+i] if i<2 else ps[15].insert_paragraph_before()
 p.clear();simple(p,s,12,False,3,7);p.paragraph_format.line_spacing=Pt(15)
delete(ps[15]);delete(ps[238]);ps[239].paragraph_format.page_break_before=True
ts[2].rows[-1].cells[0].paragraphs[0].runs[0].text=''
figs=['3.3.1','6.1.1','6.2.1','6.3.1','7.2.1','7.3.1','7.4.1','7.5.1','7.6.1','7.7.1','7.8.1','7.8.2','8.2.1']
for j,i in enumerate([51,85,106,125,138,147,156,165,174,181,187,190,200]):
 s=ps[i].text.split('. ',1)[1]
 s={0:'Benchmark landscapes in 2D. Colours show log₁₀(1 + f). Stars mark minima.',1:'WOA flowchart showing the three movement choices for each whale.',2:'GWO flowchart showing the ranking and update of each population.',10:'Dimension sensitivity of median fitness at N = 30.',11:'Population sensitivity of median fitness at D = 30.'}.get(j,s)
 write(ps[i],f'Figure {figs[j]}: '+s)
for t in (ts[5],ts[22]):
 for r in t.rows:
  for c in r.cells:
   for p in c.paragraphs:
    if 'Figure' in p.text:write(p,p.text.replace('Figure 2.', 'Figure 6.1.1.').replace('Figure 3.','Figure 6.2.1.').replace('Figure 4 and','Figure 6.3.1 and').replace('Figures 5–9','Figures 7.2.1–7.6.1'))
write(ps[247],ps[247].text.replace('Figure 1.', 'Figure 3.3.1.'))
titles=['3.1: Problem formulation and decision variables','3.1.1: Benchmark functions, search bounds and objectives','4.1: Natural inspiration and algorithm characteristics','5.1: Experimental settings and fairness controls','5.3.1: Summary measures for repeated trials','7.1.1: Baseline fitness across 30 paired trials','7.1.1.1: Paired Rosenbrock scores and summary statistics']
for j,n in enumerate(['Sphere','Rastrigin','Rosenbrock','Ackley'],2):
 titles.extend([f'7.{j}.1: {n} reliability and computational cost',f'7.{j}.2: {n} convergence at selected iterations'])
titles+=['7.7.1: Median fitness on original and shifted benchmarks','8.1: Comparison of solution quality, cost and stability','8.1.1: Paired Wilcoxon tests, Holm correction and effect sizes','10.1: Team plan and contribution','11.1: Programme outcomes and supporting project evidence']
assert len(titles)==len(ts)-3
for j,title in enumerate(titles,3):
 t=ts[j];q=simple(d.add_paragraph(),'Table '+title+'.',10.5,True,1,3)
 q.paragraph_format.space_before=Pt(3)
 t._tbl.addnext(q._p)
for i in [144,153,162,171]:
 delete(ps[i])
for i in [136,145,154,163]:
 for p in ps[i+3:i+8]:
  p.paragraph_format.space_after=Pt(5)
for idx,method,steps in [
(86,'WOA',['Sample and score the whales. Save the best position.','Reduce the movement scale each round. For each whale, either spiral around the best point or follow a guide. Use the best point if the coefficient vector is shorter than one and a random peer otherwise.','Keep all moves within bounds, score the new population and retain any improvement.','After the final round, return the saved best position, score and history.']),
(107,'GWO',['Sample and score the pack. Rank the three best wolves and record the leading score.','In each round, reduce the movement scale. For every wolf, average the three moves suggested by the current leaders.','Enforce the bounds, score the pack again and record the new leaders and top score.','Return the final leader, its score and the recorded history.'])]:
 anchor=ps[idx];anchor.paragraph_format.page_break_before=False
 q=simple(anchor.insert_paragraph_before(),method+' pseudocode',12,True,0)
 q.paragraph_format.page_break_before=True
 for k,step in enumerate(steps,1):
  block=simple(anchor.insert_paragraph_before(),str(k)+'.  '+step,11,False,0,6 if k==4 else 1)
  block.paragraph_format.left_indent=Pt(13);block.paragraph_format.first_line_indent=Pt(-13)
 ps[idx+1].paragraph_format.line_spacing=1.04
 for p in ps[idx+2:idx+(7 if idx==86 else 6)]:
  p.paragraph_format.line_spacing=1.10;p.paragraph_format.space_after=Pt(5)
for i in (217,219,220):
 ps[i].paragraph_format.line_spacing=1.;ps[i].paragraph_format.space_after=Pt(4)
write(ps[217],'The schedule shows planned days. Actual completion dates were not recorded.')
ps[216].paragraph_format.space_after=Pt(5)
ps[218].paragraph_format.space_before=Pt(2)
pic=ps[218].insert_paragraph_before();pic.alignment=1;pic.paragraph_format.line_spacing=1.;pic.add_run().add_picture('Planned_schedule.png',width=Mm(150))
simple(ps[218].insert_paragraph_before(),'Figure 10.1: Project schedule and task distribution.',10.5,True,1,3)
d.save(Path('.')/src.name)
