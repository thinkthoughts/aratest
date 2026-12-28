import Std

/- Integer numerator coordinates at a common positive scale represent exact
   rational quantities. Difference bounds use that same scale; ratios use
   cross multiplication with positive denominators, not integer division.
   This file models a selected mathematical contract, not the Python parser. -/
namespace RLT.ARA

def Enclosed (lo hi x : Int) : Prop := lo ≤ x ∧ x ≤ hi

-- L01 part a: scaling by a common positive denominator preserves order.
theorem L01_difference (slo shi rlo rhi s r scale : Int)
    (_scale : 0 < scale) (hs : Enclosed slo shi s) (hr : Enclosed rlo rhi r) :
    Enclosed (slo-rhi) (shi-rlo) (s-r) := by
  rcases hs with ⟨hs1,hs2⟩
  rcases hr with ⟨hr1,hr2⟩
  constructor <;> omega

-- For a/b with a,b at the same positive scale, and candidate bounds
-- ln/ld and un/ud, corner conditions encode the interval min/max bounds.
-- Positive denominators make these inequalities rational comparisons.
theorem L01_ratio (alo ahi blo bhi a b ln ld un ud : Int)
    (ha : Enclosed alo ahi a) (hb : Enclosed blo bhi b)
    (hb0 : 0 < blo) (hld : 0 < ld) (hud : 0 < ud)
    (lowerAtLo : ln*blo ≤ alo*ld) (lowerAtHi : ln*bhi ≤ alo*ld)
    (upperAtLo : ahi*ud ≤ un*blo) (upperAtHi : ahi*ud ≤ un*bhi) :
    0 < b ∧ ln*b ≤ a*ld ∧ a*ud ≤ un*b := by
  rcases ha with ⟨ha1,ha2⟩
  rcases hb with ⟨hb1,hb2⟩
  refine ⟨by omega, ?_, ?_⟩
  · have h : ln*b ≤ alo*ld := by
      by_cases hln : 0 ≤ ln
      · exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hb2 hln) lowerAtHi
      · exact Int.le_trans (Int.mul_le_mul_of_nonpos_left (by omega) hb1) lowerAtLo
    exact Int.le_trans h (Int.mul_le_mul_of_nonneg_right ha1 (by omega))
  · have h : ahi*ud ≤ un*b := by
      by_cases hun : 0 ≤ un
      · exact Int.le_trans upperAtLo (Int.mul_le_mul_of_nonneg_left hb1 hun)
      · exact Int.le_trans upperAtHi (Int.mul_le_mul_of_nonpos_left (by omega) hb2)
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_right ha2 (by omega)) h

-- L02: the eight positive and negative decisions, with latent value in interval.
theorem L02_bounds (lo hi x b : Int) (h : Enclosed lo hi x) :
    (lo > b → x > b) ∧ (hi ≤ b → ¬ x > b) ∧
    (lo ≥ b → x ≥ b) ∧ (hi < b → ¬ x ≥ b) ∧
    (hi < b → x < b) ∧ (lo ≥ b → ¬ x < b) ∧
    (hi ≤ b → x ≤ b) ∧ (lo > b → ¬ x ≤ b) := by
  rcases h with ⟨hl, hu⟩
  omega

-- Doubled coordinates avoid half-unit rational rounding arithmetic.
-- Separate grid membership/order assumption from nearest-candidate rule.
def Nearest (twiceX q r : Int) : Prop :=
  2*r-q ≤ twiceX ∧ twiceX ≤ 2*r+q

theorem L03_openBand (lo hi twiceX target q candidate : Int)
    (_hq : 0 < q) (hx : Enclosed lo hi twiceX)
    (hlo : 2*target-q < lo) (hhi : hi < 2*target+q)
    (grid : candidate = target ∨ candidate ≤ target-q ∨ target+q ≤ candidate)
    (near : Nearest twiceX q candidate) : candidate = target := by
  rcases hx with ⟨hl,hu⟩
  rcases near with ⟨nl,nu⟩
  omega

theorem L03_endpointAllowsTwo (t q : Int) (hq : 0 < q) :
    Nearest (2*t+q) q t ∧ Nearest (2*t+q) q (t+q) ∧ t ≠ t+q := by
  unfold Nearest
  omega

-- Identity premise is an observational contract (one unchanged original cell).
theorem L03_identity (observed target sourceQuantum targetQuantum : Int)
    (hval : observed = target) (hq : sourceQuantum = targetQuantum) :
    observed = target ∧ sourceQuantum = targetQuantum := ⟨hval,hq⟩

inductive Mark where
  | pass | fail | unknown
  deriving DecidableEq

def IsPass (p : Mark × Bool) : Bool := decide (p.1 = Mark.pass)
def IsPossible (p : Mark × Bool) : Bool := decide (p.1 ≠ Mark.fail)
def IsTrue (p : Mark × Bool) : Bool := p.2
def Consistent (p : Mark × Bool) : Prop :=
  (p.1 = Mark.pass → p.2 = true) ∧ (p.1 = Mark.fail → p.2 = false)

theorem completionBounds (xs : List (Mark × Bool))
    (h : ∀ p ∈ xs, Consistent p) :
    xs.countP IsPass ≤ xs.countP IsTrue ∧ xs.countP IsTrue ≤ xs.countP IsPossible := by
  induction xs with
  | nil => simp
  | cons p rest ih =>
    have hp := h p (by simp)
    have hr : ∀ a ∈ rest, Consistent a := by
      intro a ha
      exact h a (by simp [ha])
    have ⟨hl,hu⟩ := ih hr
    rcases p with ⟨m,b⟩
    cases m <;> cases b <;>
      simp [Consistent, IsPass, IsPossible, IsTrue] at hp ⊢ <;> omega

theorem L04_threshold (xs : List (Mark × Bool)) (k : Nat)
    (_valid : 0 < k ∧ k ≤ xs.length) (h : ∀ p ∈ xs, Consistent p) :
    (k ≤ xs.countP IsPass → k ≤ xs.countP IsTrue) ∧
    (xs.countP IsPossible < k → xs.countP IsTrue < k) := by
  have ⟨hl,hu⟩ := completionBounds xs h
  omega

theorem L04_permutation (xs ys : List (Mark × Bool)) (h : xs.Perm ys) :
    xs.countP IsPass = ys.countP IsPass ∧
    xs.countP IsPossible = ys.countP IsPossible :=
  ⟨h.countP_eq IsPass, h.countP_eq IsPossible⟩

-- L05: exhaustiveness premise is explicit, not inferred from successful sampling.
theorem L05_exhaustive {α β : Type} (xs : List α) (f g : α → β)
    (complete : ∀ x, x ∈ xs) (agree : ∀ x ∈ xs, f x = g x) :
    ∀ x, f x = g x := fun x => agree x (complete x)

theorem L05_counterexample {α β : Type} (xs : List α) (f g : α → β)
    (x : α) (hx : x ∈ xs) (h : f x ≠ g x) :
    ¬ (∀ y ∈ xs, f y = g y) := fun hall => h (hall x hx)

theorem L05_sampleDoesNotProveTotal :
    ∃ f g : Nat → Nat, (∀ x ∈ ([0,1] : List Nat), f x = g x) ∧
       ∃ x, f x ≠ g x := by
  refine ⟨fun _ => 0, fun n => if n=2 then 1 else 0, ?_, ⟨2, by decide⟩⟩
  intro x hx
  simp at hx
  rcases hx with rfl | rfl <;> decide

#print axioms L01_difference
#print axioms L01_ratio
#print axioms L02_bounds
#print axioms L03_openBand
#print axioms L03_endpointAllowsTwo
#print axioms L03_identity
#print axioms completionBounds
#print axioms L04_threshold
#print axioms L04_permutation
#print axioms L05_exhaustive
#print axioms L05_counterexample
#print axioms L05_sampleDoesNotProveTotal

end RLT.ARA
