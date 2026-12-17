// Render the original score through macOS's built-in sampled instruments.
import AVFoundation
import Foundation

struct NoteEvent: Decodable {
    let time: Double
    let instrument: Int
    let note: UInt8
    let velocity: UInt8
    let on: Bool
}
struct Score: Decodable {
    let duration: Double
    let events: [NoteEvent]
}
let args = CommandLine.arguments
guard args.count == 3 else { fatalError("Usage: render-midi.swift score.json output.wav") }
let score = try JSONDecoder().decode(Score.self, from: Data(contentsOf: URL(fileURLWithPath:args[1])))
let bank = URL(fileURLWithPath:"/System/Library/Components/CoreAudio.component/Contents/Resources/gs_instruments.dls")
let engine = AVAudioEngine()
let format = AVAudioFormat(standardFormatWithSampleRate:48000,channels:2)!
let programs: [UInt8] = [4,33,0,11]
let gains: [Float] = [-10,-8,-12,-15]
var samplers: [AVAudioUnitSampler] = []
for i in 0..<4 {
    let sampler = AVAudioUnitSampler()
    engine.attach(sampler)
    engine.connect(sampler,to:engine.mainMixerNode,format:format)
    try sampler.loadSoundBankInstrument(at:bank,program:programs[i],bankMSB:i==2 ? 120:121,bankLSB:0)
    sampler.masterGain=gains[i]
    samplers.append(sampler)
}
engine.mainMixerNode.outputVolume=0.75
try engine.enableManualRenderingMode(.offline,format:format,maximumFrameCount:4096)
let output=try AVAudioFile(forWriting:URL(fileURLWithPath:args[2]),settings:format.settings)
let buffer=AVAudioPCMBuffer(pcmFormat:engine.manualRenderingFormat,frameCapacity:4096)!
try engine.start()
var eventIndex=0
let end=AVAudioFramePosition((score.duration*48000).rounded())
while engine.manualRenderingSampleTime < end {
    let now=engine.manualRenderingSampleTime
    while eventIndex < score.events.count && AVAudioFramePosition((score.events[eventIndex].time*48000).rounded()) <= now {
        let e=score.events[eventIndex]
        let channel:UInt8=e.instrument==2 ? 9:0
        if e.on {samplers[e.instrument].startNote(e.note,withVelocity:e.velocity,onChannel:channel)}
        else {samplers[e.instrument].stopNote(e.note,onChannel:channel)}
        eventIndex+=1
    }
    let next=eventIndex<score.events.count ? AVAudioFramePosition((score.events[eventIndex].time*48000).rounded()):end
    let count=AVAudioFrameCount(min(4096,end-now,max(1,next-now)))
    let status=try engine.renderOffline(count,to:buffer)
    if status == .success {try output.write(from:buffer)}
    else if status == .error {fatalError("Offline music render failed")}
}
engine.stop()
print("Rendered original sampled score: \(score.duration)s")
