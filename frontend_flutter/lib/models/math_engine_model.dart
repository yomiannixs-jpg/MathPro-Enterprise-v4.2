// frontend_flutter/lib/models/math_engine_model.dart

class MathQuestion {
  final String id;
  final String field;
  final String topic;
  final String difficulty;
  final String questionText;
  final List<String> solutionSteps;
  final String finalAnswer;

  MathQuestion({
    required this.id,
    required this.field,
    required this.topic,
    required this.difficulty,
    required this.questionText,
    required this.solutionSteps,
    required this.finalAnswer,
  });

  factory MathQuestion.fromJson(Map<String, dynamic> json) {
    return MathQuestion(
      id: json['id'] ?? '',
      field: json['field'] ?? '',
      topic: json['topic'] ?? '',
      difficulty: json['difficulty'] ?? '',
      questionText: json['question'] ?? '',
      solutionSteps: List<String>.from(json['solution_steps'] ?? []),
      finalAnswer: json['final_answer'] ?? '',
    );
  }

  Map<String, dynamic> toJson() => {
    'id': id,
    'field': field,
    'topic': topic,
    'difficulty': difficulty,
    'question': questionText,
    'solution_steps': solutionSteps,
    'final_answer': finalAnswer,
  };
}