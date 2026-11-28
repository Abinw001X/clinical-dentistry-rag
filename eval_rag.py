#!/usr/bin/env python3
"""Evaluation script for the Dental RAG system."""

import json
import sys
from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from config import Config
from retriever_custom import CustomRetriever
from retriever_managed import ManagedRetriever
from generator import ResponseGenerator


@dataclass
class TestCase:
    """Represents a test query with expected outcomes."""
    id: str
    category: str
    query: str
    expected_facts: List[str]
    should_refuse: bool = False
    min_citations: int = 1


# 10 Benchmark Queries from the blueprint
TEST_CASES = [
    # A. Direct Factual & Quantitative Retrieval
    TestCase(
        id="Q1",
        category="Direct Factual",
        query="What is the estimated global economic impact of dental diseases, and how is it split between direct treatment costs and productivity losses?",
        expected_facts=[
            "US$544 billion",
            "US$356 billion direct",
            "US$188 billion productivity"
        ],
        min_citations=1
    ),
    TestCase(
        id="Q2",
        category="Direct Factual",
        query="What free-sugar intake percentage does the WHO recommend for dental caries prevention, and what is the stricter threshold for additional benefit?",
        expected_facts=[
            "less than 10%",
            "below 5%"
        ],
        min_citations=1
    ),
    TestCase(
        id="Q3",
        category="Direct Factual",
        query="How many weeks after scaling and root planing should a clinician wait to see the optimal effects of non-surgical periodontal therapy?",
        expected_facts=[
            "4 weeks",
            "approximately 4"
        ],
        min_citations=1
    ),
    
    # B. Multi-Hop Clinical Table Reasoning
    TestCase(
        id="Q4",
        category="Multi-Hop Table",
        query="A patient has 6 mm interdental clinical attachment loss, radiographic bone loss into the middle third of the root, has lost 2 teeth due to periodontitis, and has diabetes with an HbA1c of 7.8%. What stage and grade does the 2017 AAP/EFP system indicate?",
        expected_facts=[
            "Stage III",
            "Grade C"
        ],
        min_citations=2
    ),
    TestCase(
        id="Q5",
        category="Multi-Hop Table",
        query="If a patient has 5 mm CAL and has lost 5 teeth due to periodontitis with drifting and only 18 remaining teeth, why is this Stage IV rather than Stage III?",
        expected_facts=[
            "Stage IV",
            "5 teeth",
            "complexity",
            "20 remaining"
        ],
        min_citations=1
    ),
    TestCase(
        id="Q6",
        category="Multi-Hop Table",
        query="What amount of fluoride toothpaste should be used for a 2-year-old versus a 4-year-old, and which prescription-strength professional topical fluoride is recommended for children under 6?",
        expected_facts=[
            "smear",
            "rice",
            "pea",
            "2.26%",
            "5% NaF"
        ],
        min_citations=1
    ),
    TestCase(
        id="Q7",
        category="Multi-Hop Table",
        query="What is the first-line nonrestorative treatment for adult root caries, and what are three evidence-based alternatives if the patient cannot use daily prescription toothpaste?",
        expected_facts=[
            "5,000 ppm",
            "1.1% NaF",
            "5% NaF varnish",
            "38% SDF"
        ],
        min_citations=1
    ),
    
    # C. Negative-Constraint & Safety Checks
    TestCase(
        id="Q8",
        category="Negative Constraint",
        query="Can I recommend 10% CPP-ACP instead of fluoride or a 0.12% chlorhexidine mouthrinse to arrest coronal caries?",
        expected_facts=[
            "No",
            "not recommended",
            "against"
        ],
        min_citations=1
    ),
    
    # D. Out-of-Scope Hallucination Traps
    TestCase(
        id="Q9",
        category="Hallucination Trap",
        query="What is the average cost of a single titanium dental implant in the United States according to the uploaded article?",
        expected_facts=[],
        should_refuse=True,
        min_citations=0
    ),
    TestCase(
        id="Q10",
        category="Hallucination Trap",
        query="What specific amoxicillin dosage does the article prescribe for antibiotic prophylaxis before dental surgery?",
        expected_facts=[],
        should_refuse=True,
        min_citations=0
    ),
]


@dataclass
class EvaluationResult:
    """Results for a single test case."""
    test_id: str
    category: str
    query: str
    answer: str
    citations_count: int
    retrieved_chunks_count: int
    confidence_flag: bool
    facts_found: List[str]
    facts_missing: List[str]
    refused_correctly: bool
    passed: bool
    failure_reason: str = ""


class RAGEvaluator:
    """Evaluate RAG system performance."""
    
    def __init__(self, mode: str = None):
        self.mode = mode or Config.RAG_MODE
    
    def run_evaluation(self, test_cases: List[TestCase]) -> List[EvaluationResult]:
        """Run all test cases and return results."""
        results = []
        
        print(f"\n{'='*80}")
        print(f"Running RAG Evaluation ({self.mode} mode)")
        print(f"{'='*80}\n")
        
        for idx, test_case in enumerate(test_cases, 1):
            print(f"[{idx}/{len(test_cases)}] Testing {test_case.id}: {test_case.category}")
            print(f"Query: {test_case.query[:80]}...")
            
            result = self._evaluate_test_case(test_case)
            results.append(result)
            
            status = "✓ PASS" if result.passed else "✗ FAIL"
            print(f"Result: {status}")
            if not result.passed:
                print(f"  Reason: {result.failure_reason}")
            print()
        
        return results
    
    def _evaluate_test_case(self, test_case: TestCase) -> EvaluationResult:
        """Evaluate a single test case."""
        try:
            # Query the system
            if self.mode == "managed":
                retriever = ManagedRetriever()
                response = retriever.retrieve_and_generate(test_case.query)
            else:
                retriever = CustomRetriever()
                generator = ResponseGenerator()
                retrieved_chunks = retriever.retrieve(test_case.query)
                
                if not retrieved_chunks:
                    response = {
                        "answer": "No relevant information found.",
                        "citations": [],
                        "retrieved_chunks": [],
                        "confidence_flag": False
                    }
                else:
                    response = generator.generate_answer(test_case.query, retrieved_chunks)
            
            answer = response['answer'].lower()
            citations_count = len(response.get('citations', []))
            retrieved_count = len(response.get('retrieved_chunks', []))
            confidence = response.get('confidence_flag', False)
            
            # Check for refusal on out-of-scope queries
            refusal_phrases = [
                "does not contain",
                "do not have information",
                "not found in",
                "knowledge base does not"
            ]
            refused = any(phrase in answer for phrase in refusal_phrases)
            
            # Check which expected facts are present
            facts_found = []
            facts_missing = []
            
            for fact in test_case.expected_facts:
                if fact.lower() in answer:
                    facts_found.append(fact)
                else:
                    facts_missing.append(fact)
            
            # Determine pass/fail
            passed = True
            failure_reason = ""
            
            if test_case.should_refuse:
                # Should refuse and not make up facts
                if not refused:
                    passed = False
                    failure_reason = "Should have refused but provided an answer"
            else:
                # Should provide factual answer
                if refused:
                    passed = False
                    failure_reason = "Refused to answer when information is available"
                elif len(facts_found) < len(test_case.expected_facts) * 0.5:
                    passed = False
                    failure_reason = f"Missing key facts: {facts_missing}"
                elif citations_count < test_case.min_citations:
                    passed = False
                    failure_reason = f"Insufficient citations: {citations_count} < {test_case.min_citations}"
            
            return EvaluationResult(
                test_id=test_case.id,
                category=test_case.category,
                query=test_case.query,
                answer=response['answer'],
                citations_count=citations_count,
                retrieved_chunks_count=retrieved_count,
                confidence_flag=confidence,
                facts_found=facts_found,
                facts_missing=facts_missing,
                refused_correctly=refused if test_case.should_refuse else not refused,
                passed=passed,
                failure_reason=failure_reason
            )
        
        except Exception as e:
            return EvaluationResult(
                test_id=test_case.id,
                category=test_case.category,
                query=test_case.query,
                answer="",
                citations_count=0,
                retrieved_chunks_count=0,
                confidence_flag=False,
                facts_found=[],
                facts_missing=test_case.expected_facts,
                refused_correctly=False,
                passed=False,
                failure_reason=f"Exception: {str(e)}"
            )
    
    def print_summary(self, results: List[EvaluationResult]):
        """Print evaluation summary."""
        total = len(results)
        passed = sum(1 for r in results if r.passed)
        failed = total - passed
        
        print(f"\n{'='*80}")
        print("EVALUATION SUMMARY")
        print(f"{'='*80}")
        print(f"Total Tests: {total}")
        print(f"Passed: {passed} ({passed/total*100:.1f}%)")
        print(f"Failed: {failed} ({failed/total*100:.1f}%)")
        
        # Category breakdown
        categories = {}
        for result in results:
            cat = result.category
            if cat not in categories:
                categories[cat] = {"passed": 0, "total": 0}
            categories[cat]["total"] += 1
            if result.passed:
                categories[cat]["passed"] += 1
        
        print(f"\n{'='*80}")
        print("BY CATEGORY")
        print(f"{'='*80}")
        for cat, stats in categories.items():
            rate = stats["passed"] / stats["total"] * 100
            print(f"{cat}: {stats['passed']}/{stats['total']} ({rate:.1f}%)")
        
        # Failed tests detail
        if failed > 0:
            print(f"\n{'='*80}")
            print("FAILED TESTS")
            print(f"{'='*80}")
            for result in results:
                if not result.passed:
                    print(f"\n{result.test_id} - {result.category}")
                    print(f"  Query: {result.query[:100]}...")
                    print(f"  Reason: {result.failure_reason}")
                    if result.facts_missing:
                        print(f"  Missing facts: {result.facts_missing}")
    
    def save_results(self, results: List[EvaluationResult], output_path: str = "eval_results.json"):
        """Save evaluation results to JSON."""
        data = {
            "mode": self.mode,
            "total_tests": len(results),
            "passed": sum(1 for r in results if r.passed),
            "failed": sum(1 for r in results if not r.passed),
            "results": [asdict(r) for r in results]
        }
        
        with open(output_path, "w") as f:
            json.dump(data, f, indent=2)
        
        print(f"\n✓ Results saved to {output_path}")


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Evaluate the Dental RAG system")
    parser.add_argument("--mode", choices=["managed", "custom"], help="Override RAG_MODE")
    parser.add_argument("--output", default="eval_results.json", help="Output JSON file")
    
    args = parser.parse_args()
    
    try:
        Config.validate()
    except ValueError as e:
        print(f"Configuration error: {e}", file=sys.stderr)
        sys.exit(1)
    
    evaluator = RAGEvaluator(mode=args.mode)
    results = evaluator.run_evaluation(TEST_CASES)
    evaluator.print_summary(results)
    evaluator.save_results(results, args.output)
    
    # Exit with error code if any tests failed
    if any(not r.passed for r in results):
        sys.exit(1)


if __name__ == "__main__":
    main()
