import tkinter as tk

def convert_temp():
    f = float(entry_f.get())
    c = (f - 32) * 5/9
    result_label.config(text="Celsius: " + str(round(c,2)))

root = tk.Tk()
root.title("Temperature Converter")

label_f = tk.Label(root, text="Enter Fahrenheit:")
label_f.grid(row=0, column=0)

entry_f = tk.Entry(root)
entry_f.grid(row=0, column=1)

convert_btn = tk.Button(root, text="Convert", command=convert_temp)
convert_btn.grid(row=1, column=0, columnspan=2)

result_label = tk.Label(root, text="")
result_label.grid(row=2, column=0, columnspan=2)

root.mainloop()


import tkinter as tk

root = tk.Tk()
root.title("Simple Form")

# Labels
name_label = tk.Label(root, text="Name")
email_label = tk.Label(root, text="Email")

# Entry fields
name_entry = tk.Entry(root)
email_entry = tk.Entry(root)

# Grid layout
name_label.grid(row=0, column=0, padx=10, pady=10)
name_entry.grid(row=0, column=1, padx=10, pady=10)

email_label.grid(row=1, column=0, padx=10, pady=10)
email_entry.grid(row=1, column=1, padx=10, pady=10)

submit_btn = tk.Button(root, text="Submit")
submit_btn.grid(row=2, column=0, columnspan=2, pady=10)

root.mainloop()

import javax.swing.*;
import java.awt.event.*;

public class LoginWindow {

    public static void main(String[] args) {

        JFrame frame = new JFrame("Login");

        JLabel userLabel = new JLabel("Username:");
        userLabel.setBounds(50,50,100,30);

        JTextField userField = new JTextField();
        userField.setBounds(150,50,150,30);

        JLabel passLabel = new JLabel("Password:");
        passLabel.setBounds(50,100,100,30);

        JPasswordField passField = new JPasswordField();
        passField.setBounds(150,100,150,30);

        JButton loginBtn = new JButton("Login");
        loginBtn.setBounds(120,150,100,30);

        frame.add(userLabel);
        frame.add(userField);
        frame.add(passLabel);
        frame.add(passField);
        frame.add(loginBtn);

        frame.setSize(400,300);
        frame.setLayout(null);
        frame.setVisible(true);

        loginBtn.addActionListener(new ActionListener() {
            public void actionPerformed(ActionEvent e) {

                JFrame dashboard = new JFrame("Dashboard");
                JLabel welcome = new JLabel("Welcome to Dashboard");
                welcome.setBounds(100,100,200,30);

                dashboard.add(welcome);
                dashboard.setSize(400,300);
                dashboard.setLayout(null);
                dashboard.setVisible(true);

                frame.dispose();
            }
        });
    }
}