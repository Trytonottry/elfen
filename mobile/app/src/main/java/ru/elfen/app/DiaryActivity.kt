package ru.elfen.app

import android.content.Intent
import android.media.MediaPlayer
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.view.View
import android.widget.Button
import android.widget.EditText
import androidx.appcompat.app.AppCompatActivity
import java.io.File
import java.util.*

class DiaryActivity : AppCompatActivity() {
    private lateinit var mediaPlayer: MediaPlayer
    private val userDataFile by lazy { File(getExternalFilesDir(null), "entries.json") }
    private val handler = Handler(Looper.getMainLooper())

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_diary)

        mediaPlayer = MediaPlayer.create(this, R.raw.lilium_instrumental)
        mediaPlayer.isLooping = true
        mediaPlayer.start()

        val input = findViewById<EditText>(R.id.diary_input)
        val saveBtn = findViewById<Button>(R.id.save_btn)

        saveBtn.setOnClickListener {
            val text = input.text.toString().trim()
            if (text.isNotEmpty()) {
                saveEntry(text)
                input.setText("")
                maybeTriggerGlitch()
            }
        }

        // Случайное "вторжение" через 10 сек
        handler.postDelayed({ maybeTriggerIntrusion() }, 10000)
    }

    private fun saveEntry(text: String) {
        val entry = "{\"timestamp\": \"${Date().time}\", \"text\": \"$text\"}\n"
        userDataFile.appendText(entry)
    }

    private fun maybeTriggerIntrusion() {
        if (Random().nextBoolean()) {
            val intrusion = when (Random().nextInt(3)) {
                0 -> "Они называли меня монстром."
                1 -> "Ты тоже чувствуешь, как они смотрят?"
                2 -> "Боль — это единственное, что говорит, что ты жива."
                else -> ""
            }
            val input = findViewById<EditText>(R.id.diary_input)
            input.hint = intrusion
            input.setHintTextColor(resources.getColor(R.color.red))
        }
    }

    private fun maybeTriggerGlitch() {
        if (Random().nextInt(5) == 0) {
            findViewById<View>(R.id.container).setBackgroundResource(R.drawable.bg_glitch)
            handler.postDelayed({
                findViewById<View>(R.id.container).setBackgroundColor(resources.getColor(R.color.white))
            }, 2000)
        }
    }

    override fun onDestroy() {
        mediaPlayer.release()
        super.onDestroy()
    }
}