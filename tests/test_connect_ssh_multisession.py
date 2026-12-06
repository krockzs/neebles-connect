"""C02 source invariants only: Qt build and live SSH acceptance remain separate."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1] / "ui/desktop"

class SshMultiSessionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.main = (ROOT / "MainWindow.cpp").read_text()
        cls.header = (ROOT / "MainWindow.h").read_text()
        cls.pane = (ROOT / "SshPane.cpp").read_text()
        cls.term = (ROOT / "SshTerminal.cpp").read_text()

    def test_extra_stop_and_x_share_removal(self):
        self.assertIn('closeExtraSsh(sub,ssh)', self.main)
        self.assertIn('closeExtraSsh(sub,guarded)', self.main)
        body = self.main.split('void closeExtraSsh(')[1].split('void refreshSubtabActionBar(')[0]
        self.assertIn('property("sshExtra")', body)
        self.assertIn('pane->disconnectNow();', body)
        self.assertIn('sub->removeTab(index);', body)
        self.assertIn('pane->deleteLater();', body)

    def test_exact_target_and_cancelled_generation(self):
        self.assertIn('const QPointer<SshPane> target(pane)', self.main)
        self.assertIn('!target->finishCredentialRequest(generation)', self.main)
        self.assertIn('current->indexOf(target)<0', self.main)
        self.assertIn('generation != credentialGeneration_', self.pane)
        self.assertIn('++credentialGeneration_', self.pane)
        self.assertIn('owner->session_ != state', self.pane)

    def test_memory_only_and_stable_order(self):
        self.assertIn('QHash<QString, quint64> sshSequence_', self.header)
        self.assertIn('++sshSequence_[id]', self.main)
        self.assertIn('sub->insertTab(position,ssh', self.main)
        self.assertIn('savedTabSignature(p)', self.main)
        self.assertIn('snapshot.value(key,false) || ssh->connected()', self.main)

    def test_keyboard_and_existing_copy(self):
        self.assertIn('ctrl && key == Qt::Key_C && (shift || hasSelection_)', self.term)
        self.assertIn('ctrl && key==Qt::Key_V', self.term)
        self.assertIn('!send_ || !hasFocus()', self.term)
        self.assertIn('key-Qt::Key_A+1', self.term)
        self.assertIn('terminal_->copyAllTextToClipboard()', self.pane)
        self.assertIn('protocol == kVnc ? static_cast<VncPane*>(pane)->copySelectedMonitor()', self.main)

    def test_plus_icon_and_protocol_visibility(self):
        body = self.main.split(
            'void refreshSubtabActionBar('
        )[1].split('void installSubtabActionBar(')[0]

        self.assertIn(
            'if (plus) plus->setVisible(ssh != nullptr);',
            body
        )
        self.assertIn('corner->setVisible(supported);', body)
        self.assertNotIn('supported || plus', body)

        self.assertIn('plus->setIcon(QIcon(glyph));', self.main)
        self.assertIn('plus->setIconSize(QSize(18,18));', self.main)

        self.assertIn(
            'if (!dynamic_cast<SshPane*>(sub->currentWidget())) return;',
            self.main
        )

    def test_host_key_review_rechecks_after_modal(self):
        self.assertIn('review(confirm)!=QMessageBox::Yes || !stillValid()', self.pane)
        self.assertIn('if (!loadPins(doc)) return false;', self.pane)
        self.assertIn('if (doc.contains(id)) return doc.value(id).toString()==fp && stillValid()', self.pane)

if __name__ == '__main__':
    unittest.main()
