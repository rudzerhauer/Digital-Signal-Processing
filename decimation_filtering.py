import numpy as np
import scipy.io.wavfile as wavfile
import scipy.signal as signal
import matplotlib.pyplot as plt



filename = 'song.wav'  
Fs, s = wavfile.read(filename)


is_stereo = s.ndim == 2
if is_stereo:
    s = s[:, 0]  


S = np.fft.fft(s)
frequencies = np.fft.fftfreq(len(s), d=1/Fs)
idx = np.where((frequencies >= 0) & (frequencies <= 15000))[0]

plt.figure()
plt.plot(frequencies[idx], np.abs(S[idx]))
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude')
plt.title('Spectrum of Original Signal')
plt.show()

decimation_factor = 8
s_decimated = s[::decimation_factor]
Fs_decimated = Fs // decimation_factor


wavfile.write('decimated_song_Jak.wav', Fs_decimated, s_decimated)
print("Decimated signal saved as 'decimated_song_Jak.wav'. Play it externally to hear the sound.")


print("""
Explanation of Strange Sound:
The strange sound in the decimated signal is due to aliasing. When decimating by a factor of 8,
the new sampling rate is Fs/8, with a Nyquist frequency of Fs/16. Frequencies above Fs/16 in the
original signal fold back into the lower frequency range, causing distortion. This is why the
decimated signal sounds 'strange' compared to the original.
""")


order = 31
cutoff = Fs / 16  
nyquist = Fs / 2
normalized_cutoff = cutoff / nyquist
taps = signal.firwin(order + 1, normalized_cutoff, window='hamming')  
s_filtered = signal.lfilter(taps, 1, s)


S_filtered = np.fft.fft(s_filtered)
plt.figure()
plt.plot(frequencies[idx], np.abs(S_filtered[idx]))
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude')
plt.title('Spectrum of Filtered Signal')
plt.show()


s_filtered_decimated = s_filtered[::decimation_factor]
wavfile.write('filtered_decimated_song_Jak.wav', Fs_decimated, s_filtered_decimated)
print("Filtered and decimated signal saved as 'filtered_decimated_song_Jak.wav'. Play it externally to hear the sound.")


filename_stereo = 'song_stereo.wav' 
try:
    Fs, s_stereo = wavfile.read(filename_stereo)
    if s_stereo.ndim == 2:
        print("Processing stereo file...")
        s_left = s_stereo[:, 0]
        s_right = s_stereo[:, 1]
        
     
        s_left_filtered = signal.lfilter(taps, 1, s_left)
        s_right_filtered = signal.lfilter(taps, 1, s_right)
        
     
        s_left_decimated = s_left_filtered[::decimation_factor]
        s_right_decimated = s_right_filtered[::decimation_factor]
        
       
        s_filtered_decimated_stereo = np.column_stack((s_left_decimated, s_right_decimated))
        
        
        wavfile.write('filtered_decimated_song_stereo.wav', Fs_decimated, s_filtered_decimated_stereo)
        print("Stereo filtered and decimated signal saved as 'filtered_decimated_song_stereo.wav'.")
        
     
    else:
        print("Warning: 'song_stereo.wav' is not a stereo file.")
except FileNotFoundError:
    print("Stereo file 'song_stereo.wav' not found. Skipping bonus.")