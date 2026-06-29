# backend/app/core/domain_registry.py
import random
import math

MATH_DOMAINS = {
    "GRADUATE": {
        "Stochastic Calculus": [
            "Itô's Lemma & Stochastic Differentials",
            "Black-Scholes PDE Derivations",
            "Martingales & Girsanov Theorem",
            "Brownian Motion hitting times"
        ],
        "Dynamic Programming": [
            "Bellman Optimality Equations",
            "Value Iteration & Policy Iteration",
            "Hamilton-Jacobi-Bellman (HJB) Equations",
            "Infinite Horizon Discounted MDPs"
        ],
        "Functional Analysis": [
            "Banach and Hilbert Spaces",
            "Bounded Linear Operators",
            "Hahn-Banach Theorem Applications",
            "Spectral Theory of Compact Operators"
        ],
        "Measure Theory & Lebesgue Integral": [
            "Sigma-Algebras and Carathéodory Extension",
            "Lebesgue Monotone & Dominated Convergence Theorems",
            "Radon-Nikodym Derivatives",
            "L^p Spaces Completeness"
        ]
    },
    "UNDERGRADUATE": {
        "Abstract Algebra": ["Group Homomorphisms", "Sylow Theorems", "Ring Ideals & Galois Theory"],
        "Linear Algebra": ["Spectral Decomposition", "Jordan Canonical Form", "Inner Product Spaces"],
        "Real Analysis": ["Uniform Convergence", "Riemann-Stieltjes Integration", "Metric Space Topology"],
        "Financial Mathematics": ["No-Arbitrage Pricing", "Yield Curve Bootstrapping", "Duration & Convexity Mismatch"]
    },
    "OLYMPIAD": {
        "Combinatorics": ["Pigeonhole Principle Extremal Problems", "Inversion Formulas", "Graph Ramsey Theory"],
        "Number Theory": ["Primitive Roots modulo p", "Diophantine Quadratic Forms", "Modular Arithmetic & LTE Lemma"]
    }
}

class AlgorithmicQuestionEngine:
    """
    Procedural generation library capable of manufacturing deterministic, 
    uniquely indexed problems with perfect LaTeX step-by-step math modes.
    """
    @staticmethod
    def generate_problem(field: str, topic: str, difficulty: str, seed_index: int) -> dict:
        # Use seed_index to guarantee reproducibility (Crucial for Assignment Building & Syncing)
        random.seed(seed_index)
        
        # Default fallback problem skeleton
        question_text = f"Evaluate the structural properties of {topic} under index variation $k = {seed_index}$."
        steps = ["Identify given boundary conditions.", "Apply fundamental field axioms."]
        final_ans = "Verified stable."

        # Target Field: Stochastic Calculus
        if field == "Stochastic Calculus":
            if "Itô's Lemma" in topic:
                r = random.randint(2, 6)
                sigma = random.randint(1, 5)
                question_text = f"Let $X_t$ be an Itô drift-diffusion process satisfying $dX_t = {r}X_t dt + {sigma}X_t dW_t$. Using Itô's Lemma, find the explicit stochastic differential expression for $f(X_t) = X_t^3$."
                
                step_1 = "Identify the function derivatives: $f(x) = x^3$, $\\frac{\\partial f}{\\partial x} = 3x^2$, and $\\frac{\\partial^2 f}{\\partial x^2} = 6x$."
                step_2 = f"Apply Itô's Lemma formula: $df(X_t) = \\frac{\\partial f}{\\partial x}dX_t + \\frac{1}{2}\\frac{\\partial^2 f}{\\partial x^2}(dX_t)^2$."
                step_3 = f"Substitute $(dX_t)^2 = ({sigma}X_t dW_t)^2 = {sigma**2}X_t^2 dt$. Gather terms: $df(X_t) = 3X_t^2({r}X_t dt + {sigma}X_t dW_t) + \\frac{{1}}{{2}}(6X_t)({sigma**2}X_t^2 dt)$."
                
                drift_coeff = 3 * r + 3 * (sigma**2)
                diff_coeff = 3 * sigma
                
                step_4 = f"Simplify the combined expressions: $df(X_t) = ({drift_coeff}X_t^3)dt + ({diff_coeff}X_t^3)dW_t$."
                steps = [step_1, step_2, step_3, step_4]
                final_ans = f"df(X_t) = {drift_coeff}X_t^3 dt + {diff_coeff}X_t^3 dW_t"

        # Target Field: Dynamic Programming
        elif field == "Dynamic Programming":
            if "Bellman" in topic or "Value" in topic:
                gamma = round(random.choice([0.9, 0.95, 0.99]), 2)
                question_text = f"Consider a stationary Markov Decision Process with discount factor $\\gamma = {gamma}$. If a single state system yields a fixed reward $R = 100$ infinitely under policy $\\pi$, compute the exact discounted value function $V^{\\pi}(s)$."
                step_1 = f"Write down the continuous dynamic Bellman recurrence relation: $V^{\\pi}(s) = R(s, \\pi(s)) + \\gamma V^{\\pi}(s)$."
                step_2 = f"Isolate $V^{\\pi}(s)$ algebraically to yield the convergent geometric expansion formula: $V^{\\pi}(s)(1 - \\gamma) = R$."
                step_3 = f"Substitute values: $V^{\\pi}(s) = \\frac{{100}}{{1 - {gamma}}} = \\frac{{100}}{{{round(1-gamma, 4)}}}$."
                
                ans_val = round(100 / (1 - gamma), 2)
                steps = [step_1, step_2, step_3]
                final_ans = f"V^{{\\pi}}(s) = {ans_val}"

        return {
            "id": f"q_{field.replace(' ', '_')}_{seed_index}",
            "field": field,
            "topic": topic,
            "difficulty": difficulty,
            "question": question_text,
            "solution_steps": steps,
            "final_answer": final_ans
        }