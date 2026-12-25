import Foundation
import Vision
import AppKit

guard CommandLine.arguments.count >= 3 else {
    fputs("Usage: vision_ocr <image_path> <zh|en>\n", stderr)
    exit(1)
}

let imagePath = CommandLine.arguments[1]
let langArg = CommandLine.arguments[2]

guard let nsImage = NSImage(contentsOfFile: imagePath),
      let cgImage = nsImage.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
    fputs("Failed to load image: \(imagePath)\n", stderr)
    exit(2)
}

let request = VNRecognizeTextRequest()
request.recognitionLevel = .accurate
request.usesLanguageCorrection = true
request.recognitionLanguages = (langArg == "zh") ? ["zh-Hans", "en-US"] : ["en-US"]

let handler = VNImageRequestHandler(cgImage: cgImage, options: [:])
do {
    try handler.perform([request])
} catch {
    fputs("Vision error: \(error)\n", stderr)
    exit(3)
}

struct LineItem: Codable {
    let text: String
    let bbox: [Int] // [ymin, xmin, ymax, xmax] normalized 0..1000, top-left origin
    let confidence: Float
}

var results: [LineItem] = []
if let observations = request.results {
    for obs in observations {
        guard let candidate = obs.topCandidates(1).first else { continue }
        let box = obs.boundingBox
        let xmin = max(0, min(1000, Int((box.origin.x * 1000.0).rounded())))
        let xmax = max(0, min(1000, Int(((box.origin.x + box.size.width) * 1000.0).rounded())))
        let ymin = max(0, min(1000, Int(((1.0 - (box.origin.y + box.size.height)) * 1000.0).rounded())))
        let ymax = max(0, min(1000, Int(((1.0 - box.origin.y) * 1000.0).rounded())))
        results.append(LineItem(
            text: candidate.string,
            bbox: [ymin, xmin, ymax, xmax],
            confidence: candidate.confidence
        ))
    }
}

let encoder = JSONEncoder()
encoder.outputFormatting = [.prettyPrinted]
if let data = try? encoder.encode(results), let json = String(data: data, encoding: .utf8) {
    print(json)
}
