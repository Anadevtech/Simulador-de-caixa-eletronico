senha_correta = '1234'
saldo = 2000.0
tentativas_restantes = 3
usuario_bloqueado = False

print('--------------------------------------------------------------')
print('                  BEM VINDO AO BANCO DIGITAL!                 ')
print('--------------------------------------------------------------')

while tentativas_restantes > 0:
    senha_digitada = input('Digite uma senha de 4 dígitos: ')
    if senha_digitada == senha_correta:
     print('Acesso Permitido!')
     break
    else:
        tentativas_restantes -=1
        print(f'Senha Incorreta! Tente Novamente,você tem mais {tentativas_restantes} tentativas')
if tentativas_restantes == 0:
    usuario_bloqueado = True
if usuario_bloqueado:
      print('[ALERTA DE SEGURANÇA] Conta bloqueada por excesso de tentativas')
      print('Procure o suporte do banco')
else:
    loop_sistema = True
    while loop_sistema:
       print('--------------------------------------------------------')
       print('                  MENU PRINCIPAL                        ')
       print('--------------------------------------------------------')

       print('1- Verificar Saldo')
       print('2- Sacar Dinheiro')
       print('3- Depositar Dinheiro')
       print('4- Sair do Sistema')
       opcao = input('Escolha uma opção de (1-4): ')
       if opcao == '1':
         print(f'O seu saldo atual é: R${saldo}')
       elif opcao == '2':
         valor_saque = float(input('Digite o valor do saque: R$'))
         if valor_saque <= 0:
           print('Valor Inválido')
         elif valor_saque > saldo:
           print('Saldo Insuficiente para realizar o saque!')
         else:
           saldo -= valor_saque
           print(f'Saque de R${valor_saque:.2f} realizado com sucesso!')
       elif opcao == '3':
             valor_deposito = float(input('Digite o valor do depósito: R$'))
             if valor_deposito > 0:
              saldo += valor_deposito
              print(f'Depósito de: R${valor_deposito:.2f} Realizado com Sucesso!')
             else:
              print('Valor Inválido')
       elif opcao == '4':
            print('Obrigada por usar nosso banco digital.Sessão Encerrada com Sucesso!')
            loop_sistema = False
       else:
        print('Opcão Inválida! Tente Novamente')