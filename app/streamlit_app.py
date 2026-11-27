import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
import matplotlib.pyplot as plt
from math_engine.recurrence import term_matrix, benchmark, companion_matrix
from math_engine.eigen import characteristic_polynomial, polynomial_roots, closed_form
from db.database import Database

st.set_page_config(page_title="Linear Recurrence Solver", page_icon="🔢", layout="wide")
st.title("Linear Recurrence and Fibonacci Solver")
st.caption("From-scratch matrix algorithms • eigenvalue analysis • SQLite history")

db=Database()
presets={
    "Fibonacci": ([1,1],[0,1]),
    "Tribonacci": ([1,1,1],[0,0,1]),
    "Custom": ([1,1],[0,1])
}
kind=st.sidebar.selectbox("Recurrence type", list(presets))
default_c,default_i=presets[kind]
name=st.sidebar.text_input("Recurrence name", kind)
coeff_text=st.sidebar.text_input("Coefficients (newest to oldest)", ",".join(map(str,default_c)))
initial_text=st.sidebar.text_input("Initial terms (a0, a1, ...)", ",".join(map(str,default_i)))
try:
    coeff=[int(x.strip()) for x in coeff_text.split(",")]
    initial=[int(x.strip()) for x in initial_text.split(",")]
    if not coeff or len(coeff)!=len(initial): raise ValueError("Coefficient and initial-term counts must match.")
    if len(coeff)>6: raise ValueError("Please use recurrence order 6 or less for eigenanalysis.")
    valid=True
except Exception as exc:
    st.error(str(exc)); valid=False

if valid:
    if "rec_id" not in st.session_state:
        st.session_state.rec_id=db.add_recurrence(name,coeff,initial)
    if st.sidebar.button("Save this recurrence as a new record"):
        st.session_state.rec_id=db.add_recurrence(name,coeff,initial)
        st.success(f"Saved recurrence #{st.session_state.rec_id}")

    tab1,tab2,tab3,tab4=st.tabs(["Compute term","Eigenvalues & formula","Benchmark","Database history"])
    with tab1:
        n=st.number_input("Term index n (n ≥ 0)", min_value=0, max_value=1_000_000, value=10, step=1)
        if st.button("Compute exact term", type="primary"):
            value=term_matrix(coeff,initial,int(n))
            db.add_term(st.session_state.rec_id,int(n),value,"matrix power")
            st.metric(f"a({n})", f"{value:,}" if len(str(value))<100 else f"{len(str(value))} digits")
            if len(str(value))<500: st.code(str(value))
            else: st.info("The exact integer is stored in SQLite as text. It is hidden here because it is very large.")
            st.success("Saved computed term to SQLite.")
        '''
        st.write("Companion matrix")
        st.write(companion_matrix(coeff))
        '''
        st.subheader("Companion Matrix")
        matrix = companion_matrix(coeff)
        matrix_rows = [
            " & ".join(str(value) for value in row)
            for row in matrix
        ]
        matrix_latex = (
            r"A = \begin{bmatrix}"
            + r" \\ ".join(matrix_rows)
            + r"\end{bmatrix}"
        )
        st.latex(matrix_latex)

    with tab2:
        try:
            M=companion_matrix(coeff)
            poly=characteristic_polynomial(M)
            roots=polynomial_roots(poly)
            st.write("Characteristic polynomial coefficients (descending powers):", poly)
            st.write("Eigenvalues:", [complex(r) for r in roots])
            dominant=max(abs(complex(r)) for r in roots)
            st.metric("Dominant eigenvalue magnitude / growth factor", f"{dominant:.8g}")
            st.write("Approximate exponential growth: |a(n)| is typically governed by the dominant root, unless its coefficient is zero or roots cancel.")
            roots2, constants=closed_form(coeff,initial)
            formula=" + ".join(f"({complex(c):.6g}) × ({complex(r):.6g})^n" for r,c in zip(roots2,constants))
            st.write("Closed form (distinct roots):")
            st.code(f"a(n) = {formula}")
            if kind=="Fibonacci" and coeff==[1,1] and initial==[0,1]:
                st.success("Fibonacci: F(n) = (φⁿ − ψⁿ) / √5, where φ=(1+√5)/2 and ψ=(1−√5)/2.")
        except Exception as exc:
            st.warning(f"Closed-form/eigenanalysis could not be completed: {exc}")
    with tab3:
        max_n=st.selectbox("Benchmark maximum n", [1000,10000,100000,1000000], index=3)
        modulus=st.number_input("Benchmark modulus", min_value=2, value=1_000_000_007, step=1)
        if st.button("Run benchmark"):
            ns=sorted(set([10,100,1000,10000,100000,int(max_n)]))
            ns=[x for x in ns if x<=max_n]
            with st.spinner("Benchmarking three methods..."):
                rows=benchmark(coeff,initial,ns,int(modulus))
                db.add_benchmarks(st.session_state.rec_id,rows)
            st.success("Benchmark results saved to SQLite.")
            for r in rows: st.write(f"{r['algorithm']} | n={r['n']:,} | {r['seconds']:.6f} sec")
            fig,ax=plt.subplots()
            for method in dict.fromkeys(r["algorithm"] for r in rows):
                subset=[r for r in rows if r["algorithm"]==method]
                ax.plot([r["n"] for r in subset],[r["seconds"] for r in subset],marker="o",label=method)
            ax.set_xscale("log"); ax.set_yscale("log")
            ax.set_xlabel("n (log scale)"); ax.set_ylabel("Runtime in seconds (log scale)")
            ax.set_title("Runtime comparison"); ax.legend(); ax.grid(True,which="both",alpha=.25)
            st.pyplot(fig)
    with tab4:
        st.subheader("Saved recurrences")
        st.dataframe(db.list_recurrences(), use_container_width=True)
        st.subheader("Recent computed terms for current recurrence")
        st.dataframe(db.recent_terms(st.session_state.rec_id), use_container_width=True)
