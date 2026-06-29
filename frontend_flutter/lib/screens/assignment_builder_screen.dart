// frontend_flutter/lib/screens/assignment_builder_screen.dart
import 'package:flutter/material.dart';
import 'package:flutter_tex/flutter_tex.dart'; // Handles complex parsing environments cleanly
import '../models/math_engine_model.dart';

class AssignmentBuilderScreen extends StatefulWidget {
  const AssignmentBuilderScreen({Key? key}) : super(key: key);

  @override
  _AssignmentBuilderScreenState createState() => _AssignmentBuilderScreenState();
}

class _AssignmentBuilderScreenState extends State<AssignmentBuilderScreen> {
  final List<MathQuestion> _generatedPreviewQuestions = [
    MathQuestion(
      id: "q_stoch_1",
      field: "Stochastic Calculus",
      topic: "Itô's Lemma",
      difficulty: "Graduate",
      questionText: r"Let $X_t$ satisfy $dX_t = 3X_t dt + 2X_t dW_t$. Find $df(X_t)$ for $f(X_t) = X_t^3$.",
      solutionSteps: [
        r"Find derivatives: $f'(x) = 3x^2, f''(x) = 6x$.",
        r"Apply expansion matching: $df(X_t) = 3X_t^2 dX_t + \frac{1}{2}(6X_t)(dX_t)^2$.",
        r"Reduce using quadratic variation identities: $df(X_t) = (21X_t^3)dt + (6X_t^3)dW_t$."
      ],
      finalAnswer: r"df(X_t) = 21X_t^3 dt + 6X_t^3 dW_t",
    )
  ];

  bool _isSaving = false;

  void _saveAssignmentToCloudBank() async {
    setState(() => _isSaving = true);
    // Simulate programmatic API channel dispatch
    await Future.delayed(const Duration(milliseconds: 1200));
    setState(() => _isSaving = false);
    
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(
        content: Text("Success: Assignment saved to system bank pipeline securely!"),
        backgroundColor: Colors.teal,
      ),
    );
  }

  @override
  Widget build(BuildContext constructorsContext) {
    return Scaffold(
      backgroundColor: const Color(0xFF0B0E1A),
      appBar: AppBar(
        title: const Text("MathPro Enterprise Assignment Suite"),
        backgroundColor: const Color(0xFF1A1F2F),
        actions: [
          ElevatedButton.icon(
            onPressed: _isSaving ? null : _saveAssignmentToCloudBank,
            icon: _isSaving 
              ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2, color: Colors.white))
              : const Icon(Icons.cloud_upload),
            label: Text(_isSaving ? "Saving..." : "Save Assignment to Bank"),
            style: ElevatedButton.styleFrom(backgroundColor: Colors.emerald, padding: const EdgeInsets.symmetric(horizontal: 16)),
          ),
          const SizedBox(width: 15),
        ],
      ),
      body: ListView.builder(
        padding: const EdgeInsets.all(16),
        itemCount: _generatedPreviewQuestions.length,
        itemBuilder: (context, index) {
          final item = _generatedPreviewQuestions[index];
          return Card(
            color: const Color(0xFF1A1F2F),
            margin: const EdgeInsets.all(8),
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
            child: Padding(
              padding: const EdgeInsets.all(16.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    justifyAxisAlignment: MainbarSpaceBetween,
                    children: [
                      Chip(label: Text(item.field), backgroundColor: Colors.blueAccent),
                      Chip(label: Text(item.difficulty), backgroundColor: Colors.amber),
                    ],
                  ),
                  const Divider(color: Colors.white24, height: 20),
                  const Text("PROBLEM EXTRAS / PREVIEW", style: TextStyle(color: Colors.grey, fontSize: 12, fontWeight: FontWeight.bold)),
                  const SizedBox(height: 8),
                  
                  // Primary LaTeX safe rendering zone block
                  TeXView(
                    child: TeXViewColumn(children: [
                      TeXViewDocument(item.questionText, style: const TeXViewStyle(padding: TeXViewPadding.all(4))),
                      const TeXViewDocument(r"<br><b>Step-by-Step Explicit Verification Pipeline:</b>", style: TeXViewStyle(foregroundColor: Colors.tealAccent)),
                      ...item.solutionSteps.map((step) => TeXViewDocument("• $step", style: const TeXViewStyle(padding: TeXViewPadding.vertical(2)))),
                      TeXViewDocument("<br><b>Final System Output:</b> ${item.finalAnswer}", style: const TeXViewStyle(foregroundColor: Colors.lightGreenAccent)),
                    ]),
                  ),
                ],
              ),
            ),
          );
        },
      ),
    );
  }
}