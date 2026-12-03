// Render the first page of a PDF (optionally with an overlay PDF drawn on top,
// as LaTeX's overpic did) to a PNG on a white background.
// Usage: swift pdf2png.swift <base.pdf> <out.png> [overlay.pdf]
import Foundation
import PDFKit
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers

let args = CommandLine.arguments
guard args.count >= 3 else {
    FileHandle.standardError.write("usage: pdf2png base.pdf out.png [overlay.pdf]\n".data(using: .utf8)!)
    exit(2)
}

func page(_ path: String) -> PDFPage {
    guard let doc = PDFDocument(url: URL(fileURLWithPath: path)), let p = doc.page(at: 0) else {
        FileHandle.standardError.write("cannot read \(path)\n".data(using: .utf8)!)
        exit(1)
    }
    return p
}

let base = page(args[1])
let box = base.bounds(for: .cropBox)
// Aim for ~3x the PDF's point size, capped so very large pages stay reasonable.
let maxPixels: CGFloat = 2400
let scale = min(3.0, maxPixels / max(box.width, box.height))
let w = Int((box.width * scale).rounded()), h = Int((box.height * scale).rounded())

let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: 0,
                    space: CGColorSpace(name: CGColorSpace.sRGB)!,
                    bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
ctx.setFillColor(CGColor(red: 1, green: 1, blue: 1, alpha: 1))
ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
ctx.interpolationQuality = .high

func draw(_ p: PDFPage) {
    let b = p.bounds(for: .cropBox)
    ctx.saveGState()
    ctx.scaleBy(x: CGFloat(w) / b.width, y: CGFloat(h) / b.height)
    p.draw(with: .cropBox, to: ctx)
    ctx.restoreGState()
}
draw(base)
if args.count >= 4 { draw(page(args[3])) }

let img = ctx.makeImage()!
let dest = CGImageDestinationCreateWithURL(URL(fileURLWithPath: args[2]) as CFURL,
                                           UTType.png.identifier as CFString, 1, nil)!
CGImageDestinationAddImage(dest, img, nil)
CGImageDestinationFinalize(dest)
print("\(args[2]) \(w)x\(h)")
